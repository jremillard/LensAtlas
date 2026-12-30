"""Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (12.829, 10.622667),
    2: (7.533, 28.224579),
    3: (4.0, 54.07985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.05422, -0.00013691, -2.3575e-07, -5.3927e-09, 2.4048e-10, -3.6885e-12),
    2: (-0.0003, -6.1808e-05, 2.7904e-07, 3.548e-09, 1.716e-11, 5.7399e-14),
    4: (0.122, 2.6858e-05, 1.0706e-07, 5.2652e-10, 1.2697e-12, -9.1989e-15),
    5: (-0.02141, 5.1098e-05, -3.5822e-08, 5.5418e-09, -2.7229e-11, -1.3648e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (59.908, 2.5, 1.683),  # 1
        (26.433, 5.5, None),
        (56.679, 4.492, 1.51728),
        (-13.112, d4, None),
        (-40.106, 4.0, 1.5834),  # 5
        (-34.29, 6.0, None),
        (-11.52, 1.044, 1.7495),
        (-36.299, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-9")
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
