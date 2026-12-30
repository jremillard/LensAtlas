"""Zoom projector lens 127 to 255 mm, F/6.3, with plastic aspheres, for a flat display. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d3, d6, d8
    1: (-80.9854, 2.2378, 113.9058, 54.5465),
    2: (-27.4886, 87.819, 0.7132, 30.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -5.0583e-07, 2.9906e-10, -1.7018e-13, -1.885e-16, -3.9e-20, 1.643e-22),
    11: (0.0, 9.5975e-09, -1.0386e-11, -5.21e-15, -1.0665e-18, 4.132e-22, 6.12e-25),
    12: (0.0, 2.3299e-07, 8.3416e-11, 3.2125e-15, 4.2519e-18, 2.3713e-21, 8.5905e-25),
    13: (0.0, -2.5822e-07, -9.1341e-12, -9.2901e-16, 2.8111e-19, 2.3e-22, -5.5377e-26),
}  # fmt: skip


def rows(d1, d3, d6, d8):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (235.6873, 9.508, 1.48914),
        (-433.4475, d3, None),
        (-810.588, 2.0, 1.64128),
        (63.9254, 4.4699, 1.81265),  # 5
        (87.303, d6, None),
        (69.5601, 6.2922, 1.59495),
        (112.1866, d8, None),
        (-42.0495, 4.0, 1.81265),
        (-261.2156, 0.295, None),  # 10
        (-645.2294, 27.1426, 1.49354),
        (-56.4311, 0.19456, None),
        (243.9553, 59.21634, 1.49354),
        (-90.5093, 240.15401, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5313330A/example-7")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
