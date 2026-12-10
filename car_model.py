
import trimesh
import numpy as np
from OpenGL.GL import *
from PIL import Image


class CarModel:

    def __init__(self, model_path):

        print("Loading Porsche model...")

        scene = trimesh.load(model_path, force="scene")
        meshes = scene.dump()

        self.parts = []
        all_vertices = []

        for mesh in meshes:

            material = mesh.visual.material

            material_name = getattr(
                material,
                "name",
                ""
            ).lower()

            # Skip problematic overlapping materials

            if material_name == "black" and mesh.area > 10:
             continue

            if material_name == "coat":
             continue

            if mesh.extents[1] < 0.001 and mesh.area > 5:
                continue

            vertices = np.asarray(
                mesh.vertices,
                dtype=np.float32
            )

            faces = np.asarray(
                mesh.faces,
                dtype=np.int32
            )

            if len(vertices) == 0 or len(faces) == 0:
                continue

            normals = np.asarray(
                mesh.vertex_normals,
                dtype=np.float32
            )

            # Get UV coordinates
            uv = getattr(mesh.visual, "uv", None)

            if uv is not None:

                uv = np.asarray(
                    uv,
                    dtype=np.float32
                )

                if len(uv) != len(vertices):
                    uv = None

            # Get material color
            color = getattr(
                material,
                "baseColorFactor",
                None
            )

            if color is None:
                color = [255, 255, 255, 255]

            color = np.asarray(
                color,
                dtype=np.float32
            ).flatten()

            if len(color) == 3:
                color = np.append(color, 255)

            if len(color) == 1:
                color = np.array([
                    color[0],
                    color[0],
                    color[0],
                    255
                ])

            color = color[:4]

            if np.max(color) > 1:
                color /= 255.0

            # Get texture image
            texture_image = getattr(
                material,
                "baseColorTexture",
                None
            )

            texture_id = None

            if texture_image is not None and uv is not None:

                try:

                    if isinstance(texture_image, Image.Image):

                        image = texture_image.convert("RGBA")

                    else:

                        image = Image.fromarray(
                            np.asarray(texture_image)
                        ).convert("RGBA")

                    image_data = np.asarray(
                        image,
                        dtype=np.uint8
                    )

                    height, width, channels = image_data.shape

                    texture_id = glGenTextures(1)

                    glBindTexture(
                        GL_TEXTURE_2D,
                        texture_id
                    )

                    glTexParameteri(
                        GL_TEXTURE_2D,
                        GL_TEXTURE_MIN_FILTER,
                        GL_LINEAR_MIPMAP_LINEAR
                    )

                    glTexParameteri(
                        GL_TEXTURE_2D,
                        GL_TEXTURE_MAG_FILTER,
                        GL_LINEAR
                    )

                    glTexParameteri(
                        GL_TEXTURE_2D,
                        GL_TEXTURE_WRAP_S,
                        GL_REPEAT
                    )

                    glTexParameteri(
                        GL_TEXTURE_2D,
                        GL_TEXTURE_WRAP_T,
                        GL_REPEAT
                    )

                    glPixelStorei(
                        GL_UNPACK_ALIGNMENT,
                        1
                    )

                    glTexImage2D(
                        GL_TEXTURE_2D,
                        0,
                        GL_RGBA,
                        width,
                        height,
                        0,
                        GL_RGBA,
                        GL_UNSIGNED_BYTE,
                        image_data
                    )

                    glGenerateMipmap(GL_TEXTURE_2D)

                    glBindTexture(GL_TEXTURE_2D, 0)

                except Exception as error:

                    print("Texture loading failed:", error)
                    texture_id = None

            self.parts.append({
                "vertices": vertices,
                "faces": faces,
                "normals": normals,
                "uv": uv,
                "color": color,
                "texture": texture_id,
                "material_name": material_name
            })

            all_vertices.append(vertices)

        # Calculate model center and scale
        combined = np.vstack(all_vertices)

        self.center = (
            combined.min(axis=0) +
            combined.max(axis=0)
        ) / 2

        dimensions = (
            combined.max(axis=0) -
            combined.min(axis=0)
        )

        self.scale = 3.0 / max(dimensions)

        # Compile geometry
        print("Compiling Porsche model...")

        for part in self.parts:

            part["display_list"] = glGenLists(1)

            glNewList(
                part["display_list"],
                GL_COMPILE
            )

            glBegin(GL_TRIANGLES)

            for face in part["faces"]:

                for index in face:

                    normal = part["normals"][index]
                    vertex = part["vertices"][index]

                    glNormal3f(*normal)

                    if part["uv"] is not None:

                        tex_coord = part["uv"][index]

                        glTexCoord2f(
                            tex_coord[0],
                            tex_coord[1]
                        )

                    glVertex3f(*vertex)

            glEnd()

            glEndList()

        textured_parts = sum(
            1 for part in self.parts
            if part["texture"] is not None
        )

        print("Porsche loaded successfully!")
        print("Parts:", len(self.parts))
        print("Dimensions:", dimensions)
        print("Textured parts:", textured_parts)

    def draw(self, paint_color=(0.85, 0.025, 0.02, 1.0)):

        glPushMatrix()

        glScalef(
            self.scale,
            self.scale,
            self.scale
        )

        glTranslatef(
            -self.center[0],
            -self.center[1],
            -self.center[2]
        )

        for part in self.parts:

            # Change paint color only
            if part["material_name"] == "paint":

                glColor4f(*paint_color)

            else:

                glColor4f(*part["color"])

            # Enable texture when available
            if part["texture"] is not None:

                glEnable(GL_TEXTURE_2D)

                glBindTexture(
                    GL_TEXTURE_2D,
                    part["texture"]
                )

            else:

                glDisable(GL_TEXTURE_2D)

            glCallList(part["display_list"])

        glBindTexture(GL_TEXTURE_2D, 0)
        glDisable(GL_TEXTURE_2D)

        glColor4f(1, 1, 1, 1)

        glPopMatrix()


