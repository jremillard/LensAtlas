"""Miniature camera lens, 6 elements, 7.15 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 4
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.00099552, -0.00021858, -6.6937e-05, 2.1471e-05, -5.1922e-06),
    3: (0.0, 0.006343, -0.0037644, 0.00074794, -2.6608e-05, 0.0),
    6: (0.0, 0.006343, -0.0037644, 0.00074794, -2.6608e-05, 0.0),
    7: (0.0, -0.011406, -0.0022524, 0.00046287, -2.3269e-05, 0.0),
    8: (0.0, 0.0017339, -0.0040349, 0.00047947, -2.4385e-06, 5.5978e-06),
    9: (0.0, 0.006343, -0.0020212, 0.00076024, -0.00020097, 2.2942e-05),
    10: (0.0, -0.021638, 0.0010071, 0.0, 0.0, 0.0),
    11: (0.0, -0.012414, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0018395, -0.0026981, 0.00055056, -4.827e-05, 0.0),
    13: (-5.0867, -0.030747, 0.0086463, -0.001943, 0.00025498, -1.1882e-05),
    15: (0.0, -0.024814, 0.002531, -2.8953e-05, -5.3095e-06, 1.8505e-07),
    16: (-6.4131, -0.012137, 0.0013061, -9.131e-05, 3.2099e-06, -4.5487e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (3.704, 1.111, 1.531),
    (40.296, 0.055, None),
    (INF, 0.015, None),
    (INF, 0.0, None),  # 5
    (71.04, 0.999, 1.531),
    (-30.226, 0.218, None),
    (-12.454, 0.45, 1.651),
    (19.486, 0.112, None),
    (5.052, 0.769, 1.531),  # 10
    (4.965, 0.542, None),
    (-40.382, 1.91, 1.531),
    (-1.842, 0.292, None),
    (INF, 0.0, None),
    (-21.292, 1.0, 1.531),  # 15
    (1.907, 0.527, None),
    (INF, 0.5, 1.517),
    (INF, 1.09, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9274315B2/embodiment-4")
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
