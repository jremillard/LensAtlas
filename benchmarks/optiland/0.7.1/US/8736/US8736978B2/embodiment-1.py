"""Miniature camera lens, 5 elements, 3.96 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.059587, 0.00063738, 0.045131, -0.078708, 0.012232, 0.19541, -0.23656, 0.0),
    3: (-19.242, -0.098286, 0.12484, -0.068277, -0.046821, 0.020218, -0.078151, 0.0),
    4: (-89.903, -0.16142, 0.17968, 0.10007, -0.20312, -0.095982, 0.11966, 0.0),
    5: (-6.3514, -0.13546, 0.41884, -0.20883, 0.13324, -0.033968, 0.039534, 0.0),
    6: (-90.0, -0.12075, -0.16166, 0.75627, -1.8234, 2.8174, -1.9346, 0.37936),
    7: (1.3289, -0.025784, -0.024738, 0.029502, 0.079929, -0.0037818, -0.02526, 0.0),
    8: (-3.4479, -0.063089, -0.010293, 0.15762, -0.081939, -0.014961, 0.0029551, 0.0046279),
    9: (-0.73393, 0.11322, -0.039041, 0.038501, 0.018377, -0.0056609, -0.0059511, 0.00041527),
    10: (-16.998, -0.21658, 0.15828, -0.12242, 0.075987, -0.02648, 0.0046451, -0.00032409),
    11: (-8.6191, -0.097257, 0.047282, -0.022582, 0.0078497, -0.0017547, 0.00022485, -1.2251e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.273, None),  # 1
    (1.321, 0.446, 1.544),
    (4.397, 0.144, None),
    (3.939, 0.24, 1.64),
    (1.942, 0.304, None),  # 5
    (55.794, 0.283, 1.544),
    (-3.336, 0.387, None),
    (-0.841, 0.286, 1.64),
    (-1.057, 0.181, None),
    (2.374, 0.882, 1.544),  # 10
    (1.861, 0.6, None),
    (INF, 0.11, 1.514),
    (INF, 0.683, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8736978B2/embodiment-1")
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
