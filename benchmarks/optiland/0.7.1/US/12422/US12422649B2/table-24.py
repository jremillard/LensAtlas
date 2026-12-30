"""Camera lens, 5 elements, 16.632 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.1226, -0.00093075, -1.1729e-05, 3.4568e-07, -1.0454e-08, 1.9249e-10),
    2: (-0.025, -0.0014403, -1.9229e-05, 8.6547e-07, -3.5577e-08, 6.1229e-10),
    9: (1.1787, -0.00098037, 3.1404e-07, -1.8226e-06, 2.1966e-07, -6.3914e-09),
    10: (-1.5195, -0.00054474, 4.1466e-06, 7.5017e-08, 1.3295e-08, -3.7659e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.395, 1.8958, 1.59),  # 1
    (6.3181, 1.9445, None),
    (INF, 4.7599, None),
    (22.6107, 3.1507, 1.62),
    (-14.8456, 0.1, None),  # 5
    (7.6717, 3.3101, 1.64),
    (-50.2952, 1.8692, 1.76),
    (6.6928, 1.7942, None),
    (-14.9853, 5.0042, 1.69),
    (-19.8862, 1.0, None),  # 10
    (INF, 0.55, 1.52),
    (INF, 3.1103, None),
    (INF, 0.5, 1.52),
    (INF, 0.125, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-24")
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
