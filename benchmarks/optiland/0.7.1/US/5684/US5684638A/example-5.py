"""Zoom lens, 5 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (16.486, 8.735617),
    2: (8.099, 33.11317),
    3: (3.0, 74.068216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.726e-05, 2.5263e-07, -4.5071e-09, 7.4162e-12),
    2: (0.0, 9.8923e-05, 8.0122e-07, -4.3554e-10, 2.2974e-11),
    7: (-0.0018, 2.0309e-05, 8.9655e-08, 2.9179e-09, -2.581e-11),
    9: (-0.2174, -4.0955e-06, -5.438e-08, -1.6811e-09, 9.6896e-12),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (1394.133, 2.0, 1.72916),  # 1
        (44.644, 5.3, None),
        (56.156, 4.7, 1.76182),
        (25.279, 4.5, 1.56873),
        (-14.307, 1.0, None),  # 5
        (INF, d6, None),
        (-38.549, 3.0, 1.58423),
        (-21.698, 5.0, None),
        (-12.441, 1.8, 1.72916),
        (-88.507, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684638A/example-5")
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
