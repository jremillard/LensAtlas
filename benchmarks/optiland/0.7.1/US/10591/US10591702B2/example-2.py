"""Camera lens, 11 elements, 46.321 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    16: (0.0, 1.8484096e-06, -9.1303858e-07, 7.124057e-08, 9.3424353e-10, -3.140536e-10, 8.6032797e-12, 2.6953224e-13, -1.4114966e-14, 3.3215425e-16),
    17: (0.0, 1.0362419e-05, -1.4579874e-06, 1.8529048e-07, -8.3025727e-09, -4.080038e-10, 6.0908486e-11, -1.3517154e-12, -8.2786576e-14, 3.4650194e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (431.05813, 1.7, 1.56732),  # 1
    (24.69861, 4.91, None),
    (64.33407, 1.5, 1.48749),
    (29.22841, 2.82, None),
    (32.08779, 4.41, 1.83481),  # 5
    (73.66471, 7.66, None),
    (27.22487, 6.73, 1.6516),
    (-105.36487, 2.98, None),
    (-110.28451, 8.1, 1.497),
    (-15.506, 1.01, 1.51742),  # 10
    (-153.291, 4.61, None),
    (INF, 9.33, None),
    (-14.55619, 1.1, 1.69895),
    (196.08, 5.68, 1.497),
    (-26.0961, 0.15, None),  # 15
    (146.07815, 8.32, 1.854),
    (-30.01494, 2.73, None),
    (-49.00536, 3.02, 1.85026),
    (-35.931, 1.51, 1.58144),
    (-431.11403, 25.0, None),  # 20
    (INF, 3.2, 1.5168),
    (INF, 3.722, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10591702B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
