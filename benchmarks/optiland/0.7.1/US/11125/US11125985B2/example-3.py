"""US11125985B2/example-3: zoom lens, 28 elements, 29.022 to 100.124 mm, f/2.74 to 2.75. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d17, d25, d28, d34
    1: (29.022, 2.74, 39.6, 1.442, 4.648, 41.553, 21.503),
    2: (100.124, 2.75, None, 64.241, 1.513, 1.616, 1.776),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 4.3000648e-07, -8.2443888e-11, 4.3152167e-14, -1.8637084e-17, 4.7880576e-21, -6.049924e-25, 9.5140393e-31, 1.3245182e-32, -2.2181143e-36),
    16: (0.0, -7.3930517e-07, -1.3102806e-10, -2.4791192e-13, 1.9703935e-16, -1.2514383e-19, 2.3601526e-23, 4.0913921e-28, 6.7513066e-32, 2.1146376e-36),
    18: (0.0, 2.6473383e-07, -6.1756994e-10, 7.9388612e-12, -3.705062e-14, 9.0322833e-17, -8.8523756e-20, 1.7732453e-25, -1.1012843e-27, 2.9369501e-33),
}  # fmt: skip


def rows(d17, d25, d28, d34):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (191.78045, 2.9, (1.7725, 49.6)),  # 1
        (49.74501, 26.241, None),
        (-92.58733, 2.4, (1.618, 63.33)),
        (-1130.51571, 0.528, None),
        (106.37599, 4.46, (1.56732, 42.84)),  # 5
        (179.15187, 2.842, None),
        (163.36873, 12.49, (1.437, 95.1)),
        (-137.01357, 0.13, None),
        (173.88007, 2.46, (1.84666, 23.78)),
        (111.63652, 14.847, None),  # 10
        (62.88399, 13.78, (1.437, 95.1)),
        (1082.06862, 0.562, None),
        (535.23816, 2.4, (1.8485, 43.79)),
        (197.489, 9.71, (1.437, 95.1)),
        (-146.18434, 0.144, None),  # 15
        (75.79741, 5.61, (1.57099, 50.8)),
        (260.59055, d17, None),
        (120.982, 1.19, (1.90366, 31.31)),
        (30.39833, 7.22, None),
        (-102.70774, 1.15, (1.55032, 75.5)),  # 20
        (34.672, 5.68, (2.0509, 26.94)),
        (INF, 3.951, None),
        (-43.47989, 1.78, (1.7552, 27.51)),
        (-36.818, 0.71, (1.755, 52.32)),
        (328.63635, d25, None),  # 25
        (435.59798, 4.71, (1.437, 95.1)),
        (-50.077, 1.14, (1.80518, 25.46)),
        (-59.18006, d28, None),
        (INF, 1.68, None),  # 29: stop
        (250.78233, 2.9, (1.8919, 37.13)),  # 30
        (-160.07896, 0.118, None),
        (44.93882, 9.7, (1.48749, 70.24)),
        (-55.707, 0.5, (1.8485, 43.79)),
        (137.68892, d34, None),
        (59.79724, 7.59, (1.59349, 67)),  # 35
        (-93.44633, 0.663, None),
        (920.02516, 1.2, (1.8485, 43.79)),
        (46.894, 7.15, (1.84666, 23.83)),
        (-199.62733, 0.243, None),
        (45.04781, 8.22, (1.53775, 74.7)),  # 40
        (-55.707, 1.08, (1.84666, 23.78)),
        (29.26807, 2.057, None),
        (41.2192, 13.19, (1.437, 95.1)),
        (-23.314, 1.01, (1.65412, 39.68)),
        (233.59096, 3.361, None),  # 45
        (-637.99182, 1.14, (1.717, 47.93)),
        (83.535, 4.22, (1.80518, 25.46)),
        (-165.35896, 1.0, None),
        (INF, 2.62, (1.5168, 64.2)),
        (INF, 38.591, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11125985B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
