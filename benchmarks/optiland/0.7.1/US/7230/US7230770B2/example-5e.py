"""Projection lens for flat display panels, wide angle. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.35  # no value depends on it
DISTANCE = 614.209  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.348371e-06, 1.492361e-11, -3.574956e-15, -1.712115e-17, -1.443669e-20, 9.167589e-24),
    2: (-1.0, 1.702046e-06, 9.691752e-10, 8.188587e-12, -2.523602e-15, -4.950958e-18, 2.623718e-21),
    3: (-1.0, -3.434067e-06, 4.490748e-09, -3.256203e-13, -5.771461e-15, 3.728715e-18, -2.842311e-21),
    4: (-1.0, 3.543911e-06, -2.21963e-08, 7.69145e-11, -8.934695e-14, -4.171831e-17, 9.807816e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (211.0907, 6.5, 1.491738),  # 1
    (23.9799, 34.31563, None),
    (-71.6814, 5.5, 1.491738),
    (25.4075, 32.89334, None),
    (153.8035, 8.0, 1.833995),  # 5
    (-88.6562, 1.0, None),
    (INF, 79.06017, None),
    (INF, 8.9597, None),
    (-146.6234, 4.5, 1.48749),
    (-19.5596, 1.2, 1.833995),  # 10
    (-125.0379, 1.0, None),
    (-195.1786, 4.0, 1.62229),
    (-34.4484, 8.68541, None),
    (49.6446, 1.2, 1.833995),
    (29.6029, 7.5, 1.48749),  # 15
    (-60.8387, 0.2, None),
    (32.0703, 6.0, 1.48749),
    (-220.3389, 4.24, None),
    (INF, 25.0, 1.60738),
    (INF, 4.24, None),  # 20
    (INF, 3.0, 1.52249),
    (INF, 0.0, None),
    (INF, 3.0, 1.5094),
    (INF, 0.00059, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230770B2/example-5e")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
