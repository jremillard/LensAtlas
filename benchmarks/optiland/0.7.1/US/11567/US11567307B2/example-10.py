"""US11567307B2/example-10: zoom lens, 30 elements, 20.6 to 782 mm, f/4.2 to 7.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, d8, d15, d22
    1: (20.6, 4.2, 18.5649, 187.78, 3.2639),
    2: (126.8, 4.87, 103.2171, 79.3964, 26.9953),
    3: (782.0, 7.2, 133.1145, 0.9006, 75.5937),
}


def rows(d8, d15, d22):
    """Surfaces 1 to 54: radius, thickness, (index, Abbe number)."""
    return [
        (191.6339, 4.0, (1.51633, 64.14)),  # 1
        (125.0115, 21.0, (1.497, 81.54)),
        (-462.8619, 1.0, None),
        (151.1321, 15.0, (1.497, 81.54)),
        (-448.9555, 4.0, (1.79952, 42.22)),  # 5
        (182.656, 5.0, None),
        (114.9032, 12.0, (1.497, 81.54)),
        (260.6024, d8, None),
        (53.6145, 5.0, (1.963, 24.11)),
        (-60.8515, 2.01, (1.8061, 40.93)),  # 10
        (21.6485, 6.0, None),
        (-19.3151, 2.0, (1.713, 53.87)),
        (-128.5992, 5.5, None),
        (-18.6876, 6.0, (1.6727, 32.1)),
        (-19.1916, d15, None),  # 15
        (254.6938, 4.0, (1.497, 81.54)),
        (-91.9227, 0.2, None),
        (38.3915, 4.0, (1.497, 81.54)),
        (-684.7849, 0.5, None),
        (175.5845, 1.635, (1.804, 46.58)),  # 20
        (25.2763, 5.01, (1.53775, 74.7)),
        (-604.0159, d22, None),
        (INF, 1.8731, None),  # 23: stop
        (84.513, 5.0, (1.744, 44.79)),
        (-61.3409, 1.0, None),  # 25
        (-28.6458, 1.0, (1.834, 37.21)),
        (105.0826, 4.01, (1.51742, 52.43)),
        (-23.3224, 0.2, None),
        (-118.9121, 1.0, (1.6968, 55.53)),
        (73.8902, 3.6522, None),  # 30
        (-160.2887, 1.0, (1.6968, 55.53)),
        (74.5836, 0.2, None),
        (19.6292, 4.695, (1.80518, 25.42)),
        (39.6811, 1.0, None),
        (87.213, 1.7764, (1.60311, 60.64)),  # 35
        (21.1995, 1.5, None),
        (73.7321, 3.0465, (1.6485, 53.02)),
        (-59.7021, 0.1, None),
        (22.7123, 4.0, (1.54814, 45.78)),
        (-28.5331, 1.0, (1.84666, 23.78)),  # 40
        (120.0457, 2.0, None),
        (-42.6905, 1.0, (1.804, 46.53)),
        (27.5997, 3.7239, (1.8044, 39.59)),
        (39.4151, 2.0, None),
        (-52.743, 2.543, (1.755, 52.32)),  # 45
        (28.1567, 5.01, (1.59551, 39.24)),
        (-23.3379, 25.5624, None),
        (65.9854, 3.0, (1.84666, 23.78)),
        (174.2359, 0.7, None),
        (91.98, 4.5, (1.51633, 64.14)),  # 50
        (-28.1669, 1.0, (1.84666, 23.78)),
        (-62.7438, 6.0, None),
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 7.9214, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11567307B2/example-10")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
