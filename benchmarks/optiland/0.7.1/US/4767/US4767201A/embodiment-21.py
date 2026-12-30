"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    4: (0.725658, -0.00183166, 0.0, 1.65603e-06, 1.26256e-07, -1.16131e-09, -7.85177e-11, -1.65031e-12, -2.58014e-14, -3.56798e-16),
    7: (-0.0290324, -0.00822825, 0.0, 2.11074e-06, 1.16238e-07, -5.37651e-09, -1.89416e-10, -4.04697e-12, -7.18433e-14, -1.15012e-15),
    8: (-1.31094, 0.00370784, 0.0, -5.84832e-06, -9.85714e-08, -2.50923e-09, -2.16196e-11, -6.97822e-12, 6.37312e-14, 8.77321e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.201, 8.34, 1.60311),  # 1
    (52.395, 3.4, None),
    (-84.495, 2.04, 1.84666),
    (54.121, 3.06, None),
    (46.243, 7.49, 1.63636),  # 5
    (-54.233, 27.48, None),
    (-17.268, 2.72, 1.492),
    (-18.407, 39.77, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-21")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
