"""Miniature camera lens, 5 elements, 5.698 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.1837373, -0.0034599332, -0.00092030773, -0.00043287816, 6.8456761e-05, 0.0, 0.0),
    2: (1.7727113, 0.00041786073, -0.00070292578, -9.7292662e-05, -3.2420736e-05, 0.0, 0.0),
    6: (-7.265882, -0.0068887015, 0.001318604, -0.0017219797, 0.0014899909, -0.000209438, 0.0),
    7: (-4.7012515, -0.071574614, 0.028612791, -0.0069651667, 0.00080293395, 4.5481481e-05, 0.0),
    8: (-321.50306, -0.043283651, 0.0024446464, 0.004663148, -0.0018592828, 0.00029223668, -1.6353144e-05),
    9: (-7.5054482, -0.029501822, 0.0054686216, -0.00069626921, 4.1786279e-05, -1.0303821e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.658, 1.4, 1.583),  # 1
    (-5.642, 0.06, None),
    (-77.82, 1.05, 1.697),
    (-3.066, 0.58, 1.62),
    (4.093, 0.51, None),  # 5
    (-9.292, 1.5, 1.53),
    (-1.226, 0.1, None),
    (-6.536, 0.92, 1.544),
    (1.752, 1.0, None),
    (INF, 0.145, 1.5168),  # 10
    (INF, 0.7, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7710665B2/embodiment-10")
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
