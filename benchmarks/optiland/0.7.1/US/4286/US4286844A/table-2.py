"""US4286844A/table-2: wide-angle eyepiece with 8 elements, traced from the eye. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

CROWN = AbbeMaterial(1.6204, 60.3, model="buchdahl")
FLINT = AbbeMaterial(1.7174, 29.5, model="buchdahl")
LIGHT_FLINT = AbbeMaterial(1.6727, 32.2, model="buchdahl")

ROWS = [  # radius, thickness, material
    (INF, 14.0, "air"),
    (-45.7, 7.6, CROWN),
    (-12.1, 0.9, FLINT),
    (-23.7, 0.4, "air"),
    (64.6, 10.1, CROWN),
    (-24.9, 0.9, FLINT),
    (-43.4, 0.4, "air"),
    (26.1, 0.9, FLINT),
    (19.0, 10.9, CROWN),
    (82.3, 10.8, "air"),
    (INF, 26.9, "air"),
    (-20.8, 0.9, CROWN),
    (16.4, 3.0, LIGHT_FLINT),
    (65.2, -15.2, "air"),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4286844A/table-2")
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
print(
    json.dumps(
        {
            "f": value(lens.paraxial.f2()),
            "petzval_radius": petzval_radius(lens),
            "astig_35": astigmatic_difference(lens, 35),
            "astig_45": astigmatic_difference(lens, 45),
        }
    )
)
