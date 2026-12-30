"""Camera lens, 6 elements, 4.63 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0073486246, -0.0012947795, 0.0003897435, -0.00080838337, -0.00014103994, 4.1209943e-05, 1.1850244e-05, 5.2541751e-06),
    7: (-1.0, 0.0039133637, -0.0012647512, -0.0029540091, 0.00068598801, 0.00034314811, -0.00032364128, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -0.00038997767, -0.0063371585, 0.00046621084, -0.00020095408, -5.3512078e-05, 2.1737292e-05, -2.3466717e-06, -1.9445456e-05),
    10: (-1.0, 0.0014355894, 0.0040679846, 0.00024556746, -0.00018644191, -5.409189e-05, 7.2523622e-05, 0.0, 0.0),
    11: (-1.0, -0.0039758761, 0.0087522017, 0.0011477768, -0.0021753757, -0.00091311243, 0.00036284502, 0.0, 0.0),
    12: (-1.0, -0.017107323, 0.015834935, -0.0055191782, -0.0016540216, -0.0002374474, 0.00012690602, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-16.7519, 1.00005, 1.5891),  # 1
    (3.1819, 1.77402, None),
    (8.7837, 3.00019, 1.883),
    (-5.5932, 2e-05, None),
    (INF, 0.70002, None),  # 5
    (-4.707, 0.7, 1.6336),
    (6.9201, 0.15, None),
    (3.8976, 2.30004, 1.5339),
    (-3.8758, 0.2, None),
    (-100.0, 1.80007, 1.5339),  # 10
    (-13.3441, 0.6, None),
    (-10.8851, 0.7, 1.6336),
    (INF, 3.0, None),
    (INF, 0.8, 1.5168),
    (INF, 0.39597, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9383555B2/example-7")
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
