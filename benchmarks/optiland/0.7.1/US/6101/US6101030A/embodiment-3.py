"""Zoom viewfinder with real image, 0.33 to 0.9 times. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4, d6
    1: (8.18575, 5.27357, 1.20018),
    2: (2.09201, 5.75266, 6.81482),
    3: (1.04875, 0.85165, 12.7591),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00029818, -4.3284e-06, 4.6673e-07, -1.2519e-08),
    3: (0.0, -0.00093192, 6.7272e-05, -1.1702e-05, 5.1686e-07),
    5: (0.0, -0.00039469, -2.4546e-05, 2.6062e-06, -4.7309e-08),
    12: (0.0, -9.7128e-05, 5.0576e-06, -2.7701e-07, 4.8685e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-29.0551, 1.0, 1.58423),  # 1
        (7.2683, d2, None),
        (5.5692, 3.588, 1.49241),
        (10.447, d4, None),
        (13.1537, 3.5121, 1.49241),  # 5
        (-9.5776, d6, None),
        (INF, 13.75, 1.52542),
        (INF, 2.5529, None),
        (INF, -1.0, None),
        (11.6047, 29.5, 1.52542),  # 10
        (INF, 2.3657, None),
        (14.8811, 2.1, 1.49241),
        (-36.1329, 16.5, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6101030A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_e"] = focal_length(build(table[9:13], first=10))
out["f_2"] = focal_length(build(table[2:4], first=3))
out["f_3"] = focal_length(build(table[4:6], first=5))
out["f_123W"] = focal_length(build(table[0:6], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
