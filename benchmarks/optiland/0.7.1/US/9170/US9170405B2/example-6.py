"""Camera lens, 5 elements, 28.114 mm, f/3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    5: (0.0, 0.000173094199, -0.00045872439, -0.000450803947, 0.000631577806, -0.000389467668, 0.000112510035, -1.45680455e-05, 4.57454529e-07),
    6: (0.0, -5.51646389e-07, 0.000479779713, -0.000750858345, 0.000361911192, -7.03863703e-05, -2.43222343e-06, 2.66390237e-06, -2.72023725e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.1613, 0.76, 1.761821),  # 1
    (10.0, 2.1, 1.882997),
    (95.6598, 1.7, None),
    (INF, 4.0, None),
    (-7.7107, 3.3, 1.6779),  # 5
    (-6.8653, 5.81, None),
    (-6.9822, 0.85, 1.805181),
    (-14.166, 1.4, None),
    (42.864, 3.7, 1.882997),
    (-93.2048, 1.7, None),  # 10
    (INF, 2.8, 1.55),
    (INF, 7.279914, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9170405B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
