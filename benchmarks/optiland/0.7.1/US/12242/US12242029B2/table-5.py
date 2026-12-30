"""Miniature camera lens, 3 elements, 1.0242 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.051  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-49.459, 5.3081, -574.96, 47656.0, -2739100.0, 105600000.0, -2809600000.0, 52656000000.0, -702360000000.0, 6667900000000.0),
    2: (9.8944, -1.3525, 12.181, -933.66, 68822.0, -2656800.0, 64790000.0, -1001800000.0, 10020000000.0, -66377000000.0),
    3: (-1.8177, -4.1835, 571.42, -65870.0, 4652500.0, -217130000.0, 7032600000.0, -161670000000.0, 2668700000000.0, -31692000000000.0),
    4: (34.27, -40.138, 1447.9, -43263.0, 1050200.0, -20407000.0, 318270000.0, -3940200000.0, 37926000000.0, -276330000000.0),
    5: (-9.2426, -2.5093, 5.6131, 40.537, -387.02, 1695.0, -4880.2, 9816.5, -13868.0, 13703.0),
    6: (-0.75251, -5.6981, 11.929, 81.495, -1066.0, 5909.4, -19795.0, 41769.0, -51921.0, 24402.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.1468, 0.2604, 1.54),  # 1
    (-0.9711, 0.2122, None),
    (-0.3756, 0.22, 1.652),
    (-2.4727, 0.0404, None),
    (0.2858, 0.2515, 1.652),  # 5
    (0.4793, 0.1656, None),
    (INF, 0.0, 1.517),
    (INF, 0.3864, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12242029B2/table-5")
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
