"""Wide-angle lens, 5 elements, 2.79 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.00565, 0.000129),
    2: (0.0, 0.01315, 0.00293),
    3: (0.0, 0.0384, -0.003755),
    4: (0.0, 0.002571, -0.007844),
    5: (0.0, -0.00509, 0.001302),
    6: (0.0, 0.006984, -0.0003398),
    8: (0.0, 0.007993, -0.0002742),
    9: (0.0, 0.04508, -0.004936),
    10: (0.0, 0.07993, -0.004497),
    11: (0.0, 0.04021, 0.004511),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.607, 0.6, 1.535),  # 1
    (17.743, 0.64, None),
    (-181.316, 0.6, 1.535),
    (1.759, 2.152, None),
    (-6.764, 1.174, 1.535),  # 5
    (-2.383, 1.259, None),
    (INF, 0.466, None),
    (2.631, 1.556, 1.535),
    (-1.886, 0.1, None),
    (-1.632, 0.413, 1.614),  # 10
    (-7.979, 0.7, None),
    (INF, 0.7, 1.517),
    (INF, 1.921, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9291801B2/table-4")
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
