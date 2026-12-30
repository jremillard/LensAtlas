"""Wide-angle lens, 12 elements, 20.5 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d10
    1: (INF, 1.05, 6.23),
    2: (591.96, 2.48, 4.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.558, -1.36385e-05, -2.7802e-08, -6.54972e-11, 5.23238e-14),
    4: (-1.2325, 2.45601e-05, 3.40714e-08, 1.25606e-10, -1.51997e-14),
    19: (-1.0, -1.35372e-05, -1.06042e-08, -1.45748e-11, 0.0),
}  # fmt: skip


def rows(d7, d10):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (63.744, 2.5, 1.6779),  # 1
        (15.5, 6.48, None),
        (34.255, 2.0, 1.741),
        (25.218, 10.88, None),
        (-57.486, 2.0, 1.49782),  # 5
        (38.579, 8.73, 1.8044),
        (-1431.273, d7, None),
        (53.305, 1.0, 1.83481),
        (37.094, 6.02, 1.62374),
        (507.844, d10, None),  # 10
        (INF, 12.08, None),
        (258.113, 8.66, 1.49782),
        (-27.323, 1.0, 1.77279),
        (-85.607, 0.1, None),
        (27.957, 10.77, 1.49782),  # 15
        (-87.769, 4.29, None),
        (156.732, 5.08, 1.49782),
        (-69.917, 0.1, None),
        (-272.32, 1.0, 1.8061),
        (21.0, 9.47, 1.58913),  # 20
        (-75.047, 39.002482, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8867147B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
