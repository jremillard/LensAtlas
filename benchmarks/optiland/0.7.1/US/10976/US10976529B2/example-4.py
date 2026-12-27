"""US10976529B2/example-4: zoom lens, 30 elements, 9.297 to 715.862 mm, f/1.76 to 3.64. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, d10, d20, d22, d30
    1: (9.297, 1.76, 3.171, 291.733, 1.25, 3.168),
    2: (148.75, 1.76, 165.977, 76.414, 8.993, 47.939),
    3: (715.862, 3.64, 191.528, 4.28, 1.994, 101.521),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    11: (0.0, -1.8505954e-21, 4.0660287e-07, -6.479624e-09, 8.4021729e-10, -4.5016908e-11, 4.3463314e-13, 3.5919548e-14, -8.9257498e-16),
    22: (0.0, -7.1721817e-22, 1.6421968e-07, -5.6511999e-09, 1.7414539e-10, 7.4176985e-13, -9.7299399e-14, 1.1281878e-15, -4.4848875e-19),
    26: (0.0, 6.6507804e-22, -2.8081272e-07, -8.0962001e-09, 2.8172499e-10, -1.6052722e-12, -1.0541094e-13, 2.1399424e-15, -1.0917621e-17),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 58: radius, thickness, (index, Abbe number)."""
    return [
        (2139.20464, 4.4, (1.834, 37.16)),  # 1
        (364.30582, 1.81, None),
        (356.91706, 24.551, (1.43387, 95.18)),
        (-631.57954, 32.845, None),
        (363.79098, 15.62, (1.43387, 95.18)),  # 5
        (INF, 0.12, None),
        (311.12928, 17.786, (1.43387, 95.18)),
        (INF, 3.056, None),
        (173.42618, 14.344, (1.43875, 94.94)),
        (312.38369, d10, None),  # 10
        (17966.95009, 2.8, (1.90366, 31.31)),
        (58.23069, 8.869, None),
        (-84.20063, 1.6, (2.0509, 26.94)),
        (250.20063, 6.14, None),
        (-63.00625, 1.6, (1.91082, 35.25)),  # 15
        (110.07408, 7.175, (1.89286, 20.36)),
        (-74.53383, 0.12, None),
        (1221.00885, 7.265, (1.80518, 25.43)),
        (-54.23486, 1.62, (1.804, 46.58)),
        (2920.27855, d20, None),  # 20
        (170.68085, 9.716, (1.497, 81.54)),
        (-212.2161, d22, None),
        (138.38144, 11.874, (1.437, 95.1)),
        (-173.22291, 2.0, (1.5927, 35.31)),
        (-581.28066, 0.25, None),  # 25
        (187.81525, 9.376, (1.437, 95.1)),
        (-193.09272, 0.12, None),
        (247.72449, 2.0, (1.8, 29.84)),
        (94.42421, 12.124, (1.437, 95.1)),
        (-218.10583, d30, None),  # 30
        (INF, 4.961, None),  # 31: stop
        (-181.31491, 1.4, (1.7725, 49.6)),
        (60.63617, 0.12, None),
        (43.812, 4.595, (1.80518, 25.42)),
        (161.88836, 1.998, None),  # 35
        (-184.72282, 1.4, (1.48749, 70.24)),
        (76.6398, 8.804, None),
        (-59.38625, 4.994, (1.8044, 39.59)),
        (63.68731, 7.57, (1.80518, 25.43)),
        (-40.94272, 0.49, None),  # 40
        (-40.49943, 1.4, (1.90366, 31.31)),
        (62.39355, 6.89, (1.65844, 50.88)),
        (-77.98989, 0.12, None),
        (182.62295, 11.637, (1.673, 38.26)),
        (-182.62295, 8.122, None),  # 45
        (203.98021, 17.104, (1.63854, 55.38)),
        (-96.66561, 0.12, None),
        (134.93934, 3.934, (1.90366, 31.31)),
        (40.93543, 1.363, None),
        (41.90518, 8.18, (1.51633, 64.14)),  # 50
        (-68.68543, 0.12, None),
        (68.70379, 4.996, (1.48749, 70.24)),
        (-68.70379, 2.4, (1.91082, 35.25)),
        (INF, 0.25, None),
        (INF, 1.0, (1.51633, 64.14)),  # 55
        (INF, 33.0, (1.60863, 46.6)),
        (INF, 13.2, (1.51633, 64.14)),
        (INF, 17.329, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10976529B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 53, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[52:-1])
    )
print(json.dumps(out))
