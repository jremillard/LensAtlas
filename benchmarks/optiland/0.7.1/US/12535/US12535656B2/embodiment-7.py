"""Infrared projection lens of three plastic lenses, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (104.28, 2.8405, -82.218, 534.31, 11837.0, -294960.0, 2855800.0, -14486000.0, 37736000.0),
    3: (0.40339, -1.0632, 56.09, -1117.1, 11144.0, -64635.0, 227160.0, -478130.0, 557650.0),
    4: (-0.94205, 0.4307, -16.601, 332.58, -2834.9, 13639.0, -39450.0, 67014.0, -60578.0),
    5: (-1.0318, -0.092765, -5.055, 77.527, -442.71, 1367.4, -2513.1, 2739.4, -1641.8),
    6: (-6.3598, -0.22142, 2.5959, -8.5412, 14.973, -15.86, 10.169, -4.0873, 0.97767),
    7: (-74.672, -1.2979, 6.6216, -20.474, 44.941, -69.219, 70.343, -44.432, 15.736),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.07, None),  # 1
    (-9.015, 0.425, 1.6186),
    (-0.797, 0.294, None),
    (-0.304, 0.329, 1.6186),
    (-0.474, 0.033, None),  # 5
    (1.31, 0.761, 1.6186),
    (-1.866, 0.54, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12535656B2/embodiment-7")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
