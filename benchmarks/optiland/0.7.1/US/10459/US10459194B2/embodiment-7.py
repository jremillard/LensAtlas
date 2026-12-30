"""Infrared projection lens, 4 elements, 4.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.27729, -0.0010414, 0.3201, -1.4933, 4.1256, -5.8878, 3.8611, -0.90185),
    4: (2.4374, -0.13611, 5.9758, -41.173, 158.52, -364.46, 445.88, -221.55),
    5: (1.1828, -0.091367, 6.2869, -43.354, 174.23, -441.3, 603.97, -350.08),
    6: (-16.507, 0.37484, -2.83, 28.304, -210.32, 748.54, -1347.7, 1001.2),
    7: (-0.82237, -2.5237, 11.43, -316.43, 5287.5, -43403.0, 173980.0, -260730.0),
    8: (-0.040388, -0.033472, -25.227, 561.37, -3736.9, 4801.6, 38535.0, 48372.0),
    9: (55.397, -0.30948, 0.96788, -1.3468, -20.481, 84.776, -59.395, -35.374),
    10: (-0.54694, -0.60601, 2.9079, -11.846, 19.638, 7.4823, -75.74, 77.935),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.332, None),  # 1
    (INF, -0.332, None),
    (1.043, 0.51, 1.7863),
    (1.645, 0.03, None),
    (1.13, 0.426, 1.6181),  # 5
    (1.622, 0.397, None),
    (-1.44, 0.21, 1.6181),
    (0.594, 0.661, None),
    (-5.063, 0.599, 1.6181),
    (-0.864, 0.5, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10459194B2/embodiment-7")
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
