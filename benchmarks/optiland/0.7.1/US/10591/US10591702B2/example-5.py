"""Camera lens, 11 elements, 45.426 mm, f/2.88. Optiland 0.7.1.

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
    16: (0.0, -1.9188974e-06, -2.0138915e-07, 2.3397334e-08, 6.6841292e-10, -1.0064739e-10, -5.2934958e-13, 1.8523759e-13, -1.0287849e-16, -1.1396272e-16),
    17: (0.0, 9.1742045e-06, -7.5344617e-07, 8.2589798e-08, -2.4229216e-09, -1.4929255e-10, 1.4997132e-11, -2.5550288e-13, -1.4624103e-14, 5.0254606e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (416.72013, 1.8, 1.59551),  # 1
    (24.39567, 6.032, None),
    (86.32238, 1.6, 1.497),
    (28.86838, 0.819, None),
    (28.79568, 5.925, 1.8515),  # 5
    (84.70214, 8.003, None),
    (27.04352, 8.376, 1.6516),
    (-172.3596, 3.123, None),
    (-741.0314, 7.5, 1.497),
    (-14.73849, 1.01, 1.51742),  # 10
    (-253.76738, 4.151, None),
    (INF, 8.294, None),
    (-14.59602, 1.1, 1.69895),
    (108.99296, 5.408, 1.497),
    (-29.20712, 0.15, None),  # 15
    (134.31087, 8.157, 1.8208),
    (-27.65827, 1.993, None),
    (-49.74308, 4.552, 1.9165),
    (-29.39529, 1.047, None),
    (-26.39569, 1.5, 1.58144),  # 20
    (-365.85902, 25.0, None),
    (INF, 3.2, 1.5168),
    (INF, 1.344, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10591702B2/example-5")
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
