"""Camera lens, 5 elements, 14.9712 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.59707661, 0.00086594, 2.209e-05, 1.82e-06, -4.8e-07, 0.0),
    2: (0.0, 0.00123613, -0.00013526, -6.04e-06, 1.08e-06, 0.0),
    3: (0.0, -0.004253, 8.918e-05, 9.7e-07, 1.34e-06, 0.0),
    4: (0.0, -0.00559248, -4.613e-05, 0.00010802, -9.54e-06, 0.0),
    5: (0.0, 0.00873119, -0.00225383, 0.00055094, -7.255e-05, 0.0),
    6: (0.0, 0.00081187, -2.159e-05, 0.00057616, -0.00020034, 1.563e-05),
    7: (0.0, 0.00781721, 0.0024084, -0.00048394, -5.351e-05, 1.289e-05),
    8: (-2.62067569, 0.00221061, 0.0002636, -0.0003891, 5.629e-05, -2e-06),
    9: (0.0, -0.00870129, -0.00064519, 4.601e-05, -2.07e-06, 7.7e-07),
    10: (0.0, -0.00311062, -0.00074027, 1.898e-05, 7.29e-06, -7e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.6708423, 1.898463, 1.5315),  # 1
    (-21.20963, 0.212169, None),
    (23.99194, 1.447475, 1.615),
    (3.3601753, 0.741854, None),
    (-9.931184, 0.59547, 1.6392),  # 5
    (-4.841635, 0.261488, None),
    (-3.222737, 0.671315, 1.615),
    (-4.874588, 0.114264, None),
    (3.5284184, 1.341138, 1.5441),
    (4.0767714, 1.0, None),  # 10
    (INF, 0.21, 1.5167),
    (INF, 7.003334, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11415776B2/table-9")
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
