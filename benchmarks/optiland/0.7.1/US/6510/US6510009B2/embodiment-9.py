"""Wide-angle zoom lens for a compact camera, 7 elements, 28.97 to 77.19 mm, f/5.79 to 9.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (14.3, 5.77),
    2: (5.46, 32.15),
    3: (2.5, 55.73),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.2377e-05, -4.4771e-07, -1.6741e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-17.0345, 1.82, 1.834),  # 1
        (-209.5024, 0.3, None),
        (45.0005, 5.76, 1.51633),
        (-53.2072, 1.09, None),
        (-103.7045, 2.3, 1.52542),  # 5
        (-54.9617, 0.5, None),
        (26.1908, 4.1, 1.48749),
        (-17.0214, 1.0, None),
        (INF, d9, None),
        (-70.181, 2.8, 1.51633),  # 10
        (-23.6668, 0.35, None),
        (-51.3343, 1.4, 1.53172),
        (-220.2378, 4.42, None),
        (-13.8417, 1.72, 1.713),
        (-491.4345, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510009B2/embodiment-9")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
