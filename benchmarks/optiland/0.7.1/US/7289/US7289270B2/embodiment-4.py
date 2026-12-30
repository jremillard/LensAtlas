"""Wide-angle projection lens with room for a mirror, 88.7 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-1.7926, 0.043683, 0.016018, -0.0022504, -0.0021589, 5.0027e-05, 0.00020005, 5.2065e-06, -1.0894e-05, -9.8254e-07, 5.3285e-07, -1.3001e-08, -4.1201e-10, -6.2875e-10),
    2: (-0.8258, 0.037823, 0.020299, -0.0018558, -0.0017396, -0.00012068, 5.6398e-05, 7.1433e-06, 6.0355e-06, 2.0806e-06, -1.1649e-06, -3.3034e-09, -3.8326e-09, 5.5828e-09),
    10: (0.0, 0.0, 0.022242, 0.0, -0.010243, 0.0, 0.021165, 0.0, -0.023371, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.038495, 0.0, -0.001928, 0.0, 0.011803, 0.0, -0.015257, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.0927, 0.6176, 1.491),  # 1
    (-5.4464, 1.2476, None),
    (-20.9547, 0.247, 1.63854),
    (2.8056, 9.6616, None),
    (12.2003, 0.5709, 1.7552),  # 5
    (-14.8426, 2.5393, None),
    (INF, 0.8309, None),
    (INF, 0.281, None),
    (INF, 0.8421, None),
    (-3.1135, 0.2583, 1.491),  # 10
    (-2.9812, 0.703, None),
    (-6.1939, 0.1123, 1.834),
    (2.1486, 0.7748, 1.48749),
    (-2.962, 0.2503, None),
    (7.1937, 1.0167, 1.48749),  # 15
    (-2.3176, 1.7348, None),
    (INF, 2.0211, 1.80518),
    (INF, 2.4702, 1.61272),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289270B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
