"""US4286844A/table-1: wide-angle eyepiece, traced from the eye. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

CROWN = AbbeMaterial(1.620, 60.3, model="buchdahl")
FLINT = AbbeMaterial(1.717, 29.5, model="buchdahl")

ROWS = [  # radius, thickness, material
    (INF, 14.0, "air"),
    (-75.6, 8.4, CROWN),
    (-12.7, 1.5, FLINT),
    (-25.2, 0.5, "air"),
    (52.9, 16.8, CROWN),
    (-25.2, 1.5, FLINT),
    (-52.9, 0.5, "air"),
    (29.9, 8.4, CROWN),
    (75.6, 40.5, "air"),
    (-23.5, 1.5, CROWN),
    (14.0, 3.8, FLINT),
    (37.6, 0.0, "air"),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4286844A/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, material) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material, is_stop=i == 1
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", 2.0)
    lens.fields.set_type("angle")
    for angle in (0, 35, 45):
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    lens.updater.image_solve()  # image plane at the paraxial focus
    return lens


def petzval_radius(lens):
    total, before = 0.0, 1.0
    for surface in list(lens.surfaces)[1:-1]:
        after = value(surface.material_post.n(D))
        total += (after - before) / (before * after * value(surface.geometry.radius))
        before = after
    return abs(1 / total)


def astigmatic_difference(lens, angle):
    """Distance along the axis between the foci of two narrow pairs of rays."""

    def focus(px, py, position, direction):
        a = lens.trace_generic(0, angle / 45, px, py, D)
        x1, u1 = value(getattr(a, position)), value(getattr(a, direction)) / value(a.N)
        b = lens.trace_generic(0, angle / 45, -px, -py, D)
        x2, u2 = value(getattr(b, position)), value(getattr(b, direction)) / value(b.N)
        return -(x1 - x2) / (u1 - u2)

    return abs(focus(0, 1e-3, "y", "M") - focus(1e-3, 0, "x", "L"))


lens = build()
print(json.dumps({
    "f": value(lens.paraxial.f2()),
    "petzval": petzval_radius(lens),
    "astig35": astigmatic_difference(lens, 35),
    "astig45": astigmatic_difference(lens, 45),
}))
