"""Projection lens for a television tube, 80.6098 mm, F/0.9919. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.41038, 2.11304e-06, -3.18374e-09, 1.35516e-12, -1.86997e-16),
    2: (-3.581048, 1.00733e-07, -1.34217e-09, 6.90624e-13, -4.21295e-17),
    5: (-0.472904, -4.69588e-07, -1.04153e-09, -8.98128e-13, 4.31881e-16),
    6: (-0.354117, 5.07524e-08, -1.07603e-09, -1.09049e-12, 5.708e-16),
    9: (1.161942, -6.1454e-06, 8.77725e-09, -5.6343e-12, 1.47918e-15),
    10: (-0.3, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (77.9439, 6.17, 1.492),  # 1
    (85.9769, 28.6057, None),
    (91.9486, 20.04, 1.517),
    (-157.2398, 2.4196, None),
    (59.9102, 5.4, 1.492),  # 5
    (57.4164, 8.7941, None),
    (-6284.4831, 12.22, 1.517),
    (-80.2058, 40.9399, None),
    (-62.8213, 4.1, 1.492),
    (-50.0, 10.0, 1.487),  # 10
    (INF, 13.1, 1.551),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5440429A/table-3")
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
