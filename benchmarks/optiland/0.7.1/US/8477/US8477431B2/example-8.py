"""Miniature camera lens, 6 elements, 3.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-17.7284, 0.153377, -0.266779, 0.160277, -0.0766802, 0.0467523, -0.0618927),
    2: (-1.10348, -0.0996544, -0.0604644, -0.120108, 0.362502, -0.565162, 0.336529),
    4: (-9.55105, -0.0568883, -0.143334, 0.348944, -1.09438, 1.42113, -0.682936),
    5: (-0.487805, -0.106794, -0.0771688, 0.192865, -0.48439, 0.453593, -0.112916),
    6: (0.219297, -0.152722, -0.062379, 0.313692, -0.586919, 0.358629, 0.0),
    7: (-22.5187, -0.103072, -0.0366512, 0.0614773, -0.125085, 0.0669047, 0.0),
    8: (50.0, -0.138935, 0.0166849, -0.190029, 0.291054, -0.175927, 0.0497893),
    9: (-49.9874, -0.1536, 0.0278532, -0.00171154, 0.00227671, 0.0, 0.0),
    10: (11.4543, 0.00939852, -0.0003044, 0.00589515, -0.00202116, 0.0, 0.0),
    11: (-4.77098, -0.138838, 0.161832, -0.13312, 0.0699015, -0.0146546, 0.000649483),
    12: (0.272309, -0.132517, -0.00403474, 0.00731952, -0.000371759, 0.000117701, -5.79347e-05),
    13: (-3.07676, -0.0962083, 0.0331905, -0.00890297, 0.00150536, -0.000139775, 5.02372e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.14013, 0.325, 1.544),  # 1
    (2.84622, 0.073, None),
    (INF, 0.176, None),
    (3.3542, 0.51, 1.544),
    (-3.1192, 0.14, None),  # 5
    (-5.066, 0.25, 1.583),
    (8.6887, 0.49, None),
    (-8.1746, 0.325, 1.634),
    (7.6923, 0.12, None),
    (-6.8235, 0.638, 1.53),  # 10
    (-1.36735, 0.081, None),
    (2.81429, 0.886, 1.544),
    (1.17941, 0.7, None),
    (INF, 0.21, 1.517),
    (INF, 0.329, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8477431B2/example-8")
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
