"""Zoom lens, 11 elements, 38.5 to 160 mm, f/4.6 to 11.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d9, d16, d22
    1: (0.91, 4.76, 14.31, 7.422344),
    2: (4.49, 5.06, 8.84, 23.708183),
    3: (11.14, 5.47, 2.33, 81.921377),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 1.06972e-05, 1.66586e-07, -4.32087e-09, 5.2437e-11),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-21.129, 0.9, 1.84666),  # 1
        (-29.836, 0.2, None),
        (36.545, 2.6, 1.48749),
        (-32.427, d4, None),
        (-27.549, 1.0, 1.772499),  # 5
        (79.016, 0.89, None),
        (250.253, 1.74, 1.805181),
        (-26.52, 0.5, None),
        (INF, d9, None),
        (-12.424, 0.8, 1.834),  # 10
        (-21.309, 1.54, None),
        (-46.289, 2.7, 1.48749),
        (-17.12, 0.33, None),
        (51.781, 0.9, 1.84666),
        (21.66, 3.56, 1.583126),  # 15
        (-21.769, d16, None),
        (-41.533, 2.8, 1.84666),
        (-18.999, 0.51, None),
        (-20.655, 1.3, 1.772499),
        (1124.867, 3.97, None),  # 20
        (-18.565, 1.45, 1.772499),
        (-119.556, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6661584B2/example-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
