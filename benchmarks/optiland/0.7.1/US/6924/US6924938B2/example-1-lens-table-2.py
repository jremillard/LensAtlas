"""Zoom lens, 11 elements, 5.081 to 15.307 mm, f/2.87 to 3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21
    1: (1.0, 18.345, 1.0, 1.056302),
    2: (6.481, 8.179, 3.074, 1.077445),
    3: (15.868, 0.847, 5.883, 1.111235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (5.1558, 0.000109142, -7.88649e-07, 6.95776e-09, -2.88606e-11),
    12: (0.5678, -0.000272169, -6.04473e-06, 1.3819e-07, -1.47112e-08),
    18: (-109722.6, 0.000720399, 1.32008e-05, 7.50297e-07, -2.83837e-08),
}  # fmt: skip


def rows(d5, d10, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (29.023, 0.8, 1.84666),  # 1
        (22.712, 1.757, 1.497),
        (24.448, 0.141, None),
        (24.399, 3.354, 1.72916),
        (100.352, d5, None),  # 5
        (92.631, 0.8, 1.835),
        (6.089, 4.846, None),
        (-13.244, 0.8, 1.5168),
        (9.018, 3.524, 1.702),
        (-25.662, d10, None),  # 10
        (INF, 0.1, None),
        (7.653, 1.853, 1.6968),
        (-78.558, 2.72, None),
        (-49.283, 0.8, 1.834),
        (5.245, 1.97, 1.7725),  # 15
        (-6.596, 0.8, 1.7552),
        (2508.659, 6.154, None),
        (33.022, 1.4, 1.64769),
        (-63.392, d19, None),
        (INF, 1.98, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924938B2/example-1-lens-table-2")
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
