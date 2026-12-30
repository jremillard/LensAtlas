"""Camera lens, 7 elements, 4.005 mm, f/1.508. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.027499, -0.00022409, -1.9396e-05, 9.33e-06, -1.7869e-06, 2.0852e-07, -1.4979e-08, 6.4838e-10, -1.5335e-11, 1.505e-13),
    4: (52.196, 0.00020747, 2.3501e-05, -3.9861e-06, 6.6511e-07, -6.7162e-08, 4.2699e-09, -1.6452e-10, 3.5091e-12, -3.1103e-14),
    13: (-77.727, 0.0041713, -0.0015417, 0.00029134, -4.1352e-05, 3.9143e-06, -2.4279e-07, 9.5359e-09, -2.1379e-10, 2.0686e-12),
    14: (-496.55, -0.00097873, -0.00026313, 7.1612e-05, -1.3213e-05, 1.5285e-06, -1.1084e-07, 4.9057e-09, -1.2045e-10, 1.2538e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.041, 1.559, 1.883),  # 1
    (4.62, 4.712, None),
    (-8.99, 5.0, 1.7504),
    (-36.283, 0.1, None),
    (17.952, 2.828, 1.883),  # 5
    (-18.67, 1.636, None),
    (8.908, 3.522, 1.4378),
    (-15.24, 0.11, None),
    (7.214, 2.58, 1.497),
    (-9.646, 0.0, None),  # 10
    (-9.646, 0.7, 1.8081),
    (9.587, 1.256, None),
    (10.996, 3.213, 1.5267),
    (-179.802, 0.5, None),
    (INF, 0.5, 1.5233),  # 15
    (INF, 0.9, None),
    (INF, 0.5, 1.5168),
    (INF, 0.987, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12366731B2/embodiment-1")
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
