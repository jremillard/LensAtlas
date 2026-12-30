"""Camera lens, 4 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (1.153, -0.5606, 4.206, -48.96, 3.602, 231.2, 706.7, -6655.0, -18890.0),
    2: (39.18, -0.04565, -2.447, -5.303, 3.506, 207.5, -890.0, -21640.0, 58960.0),
    3: (1.105, -1.237, -4.509, 48.57, -231.5, -840.1, 5243.0, 43130.0, -238500.0),
    4: (2.382, -3.536, -13.46, 104.5, 32.72, -665.8, -972.8, 3735.0, 5179.0),
    5: (-222.1, -2.391, 12.05, 4.96, -52.83, -216.1, 113.8, 2322.0, -3828.0),
    6: (-0.0669, 0.1034, -0.4373, -3.41, -1.294, -20.37, -24.55, 261.0, -395.8),
    7: (-8.617, 2.285, -11.99, -5.598, 12.73, 62.17, -50.38, -48.03, 48.45),
    8: (-3.707, 0.07338, -7.828, 15.66, -18.49, -20.64, 63.25, 57.78, -13.31),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.3539, 0.2144, 1.472819),  # 1
    (5.0596, 0.17418, None),
    (-0.389, 0.13492, 1.608166),
    (-1.1267, 0.01799, None),
    (1.0634, 0.15986, 1.512221),  # 5
    (1.7431, 0.02873, None),
    (0.2988, 0.15354, 1.512221),
    (0.2761, 0.12592, None),
    (INF, 0.05397, 1.518249),
    (INF, 0.11244, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7345830B2/example-5")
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
