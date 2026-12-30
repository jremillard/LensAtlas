"""Camera lens, 4 elements, 3.23 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -0.165663, 0.0618343, -0.0172235, 0.0, 0.0),
    5: (1.55208, -0.0221979, -0.0603903, 0.0598651, -0.0294021, 0.00196156),
    6: (-1.0, 0.155053, -0.150117, 0.0904414, -0.0280318, 0.00240685),
    7: (-0.66443, 0.146958, -0.0331116, -0.00800862, 0.0107246, 0.0),
    8: (-10.3907, -0.0817303, 0.0177889, -0.0113993, 0.00359657, -0.000327151),
    9: (-3.74116, -0.0958413, 0.0344796, -0.0116108, 0.00226776, -0.000180733),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.7983, 0.816, 1.729),
    (35.0, 0.302, None),
    (-10.0652, 0.35, 1.583),
    (3.0423, 0.11, None),  # 5
    (100.0, 1.276, 1.544),
    (-1.02122, 0.07, None),
    (1.35002, 0.392, 1.583),
    (0.69964, 0.45, None),
    (INF, 0.3, 1.517),  # 10
    (INF, 0.4, None),
    (INF, 0.4, 1.517),
    (INF, 0.349, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692877B2/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
