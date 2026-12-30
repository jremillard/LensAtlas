"""Camera lens, 6 elements, 4.68 mm. Optiland 0.7.1.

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
    6: (-1.0, 0.0074926052, 0.0011460193, -0.0001861995, -0.00060312019, -8.7046884e-05, 1.1334053e-05, -2.5468386e-06, 8.7823398e-06),
    7: (-1.0, 0.011227733, 0.00067701809, -0.002935814, 0.00017148372, 0.00069277888, -0.0004224853, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 0.0071260395, -0.0050416075, -2.8899716e-05, -0.00013726197, -4.8767895e-05, 1.6086385e-06, -1.4210755e-05, -1.5652353e-05),
    10: (-1.0, 0.0012950331, 0.0024505233, 4.5322149e-05, -0.00022864912, -1.385969e-06, 0.00014225855, 0.0, 0.0),
    11: (-1.0, -0.0088321408, 0.0090509371, 0.00072509657, -0.0020201209, -0.00082840469, 0.00036787139, 0.0, 0.0),
    12: (-1.0, -0.020761457, 0.013916614, -0.0041334881, -0.0016031457, -0.00030480417, 6.3900004e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-15.0307, 1.00005, 1.5891),  # 1
    (3.1268, 1.51747, None),
    (7.7961, 3.00019, 1.883),
    (-5.4769, 2e-05, None),
    (INF, 0.7, None),  # 5
    (-4.2659, 0.7, 1.6336),
    (9.0109, 0.15, None),
    (4.0102, 2.30004, 1.5339),
    (-3.9299, 0.2, None),
    (-10000.0, 1.80007, 1.5339),  # 10
    (-16.0005, 0.50036, None),
    (-10.5053, 0.70002, 1.6336),
    (INF, 2.3, None),
    (INF, 1.2, 1.5168),
    (INF, 0.64647, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9383555B2/example-4")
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
