"""Projection television lens with liquid cooling, 90.28 mm F/1, lens 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.205306, -6.05201e-07, -7.33372e-10, 3.22224e-13, -3.52762e-17),
    2: (1.5, -1.21465e-06, 6.09643e-10, -1.8974e-13, 3.97475e-17),
    3: (8.0, 2.38762e-06, 6.05052e-10, -3.78418e-13, 5.98085e-17),
    4: (8.4, 1.7817e-06, 6.5963e-11, -1.20208e-13, 1.5085e-17),
    7: (0.0, -5.4563e-07, -1.2545e-10, 1.70354e-14, -1.41437e-17),
    8: (0.0, -1.10393e-06, 3.7307e-10, -2.13647e-13, 2.7069e-17),
    9: (-15.3, -3.51269e-08, 2.02646e-09, -1.25938e-12, 8.2305e-17),
    10: (0.0, 1.58758e-06, 2.05251e-09, -9.15005e-13, 4.99999e-17),
    11: (0.0, -1.90908e-06, 1.65847e-09, -9.59e-13, 2.77588e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (110.22, 8.874, 1.49334),  # 1
    (376.07, 16.478, None),
    (-562.36, 9.2, 1.49334),
    (-339.15, 8.9875, None),
    (76.594, 22.7, 1.59137),  # 5
    (-235.0, 3.08, None),
    (-270.0, 4.0, 1.5889),
    (-450.0, 9.3, None),
    (18535.0, 8.4, 1.49334),
    (-400.0, 29.5, None),  # 10
    (-55.499, 3.405, 1.49334),
    (-58.0, 11.49, 1.44704),
    (INF, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5946142A/lens-10")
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
