"""Camera lens, 4 elements, 12.55 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.4606, -0.00095776, -0.00013906, -1.7316e-05, -3.9531e-06, 0.0, 0.0),
    3: (-60.7129, -0.00032613, -0.001591, 0.00026821, -1.6899e-05, 0.0, 0.0),
    4: (-27.2086, 0.0045629, -0.0013099, 0.00027187, -1.5392e-05, 0.0, 0.0),
    5: (-87.2996, -0.0056317, 0.0085925, -0.0017499, 0.00011178, 0.0, 0.0),
    6: (-8.2628, -0.031859, 0.015468, -0.00315, 0.00021747, 0.0, 0.0),
    7: (6.5794, -0.036185, 0.0091878, -0.0018097, 0.00014458, 0.0, 0.0),
    8: (27.8019, -0.051734, 0.003129, -0.00063174, 0.00055784, -0.00025819, 3.7214e-05),
    9: (6.0206, -0.040498, 0.0024209, 0.0011661, -0.00076995, 0.00017626, -1.7802e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.6768, None),  # 1
    (4.0185, 2.1166, 1.546),
    (-27.4263, 0.0631, None),
    (-11.2348, 2.3963, 1.656),
    (37.165, 0.1, None),  # 5
    (9.1293, 1.01, 1.546),
    (9.4671, 1.265, None),
    (16.6904, 1.0908, 1.546),
    (5.5696, 0.6373, None),
    (INF, 0.21, 1.517),  # 10
    (INF, 3.6409, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112579B2/table-7")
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
