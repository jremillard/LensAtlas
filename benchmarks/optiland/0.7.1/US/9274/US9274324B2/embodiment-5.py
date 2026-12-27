"""US9274324B2/embodiment-5: zoom lens, 13 elements, 4.87 to 32.388 mm, f/1.44 to 3.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d11, d21, d23
    1: (4.87, 1.44201, 43.0713, 0.15, 26.6031, 2.0978, 1.9502),
    2: (12.5562, 1.90939, None, 13.9195, 8.8706, 6.7981, 2.9353),
    3: (32.3875, 3.0967, None, 21.9197, 0.15, 21.4865, 1.6711),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -1.35874e-04, 2.55577e-06, -2.09644e-08, 8.32379e-11, -1.32363e-13),
    5: (0.0, -1.5759e-04, 1.1709e-06, 1.61202e-08, -1.52295e-10, 0.0),
    12: (-0.119745, -4.32812e-05, 7.89412e-07, -4.8793e-08, 9.27803e-10, 0.0),
    13: (0.0, 4.53718e-05, 1.43143e-06, -1.04168e-07, 2.98879e-09, -2.52135e-11),
    20: (0.0, -4.10538e-05, -3.1942e-06, 2.6841e-07, -1.36043e-08, 1.62818e-10),
    21: (0.0, 3.7925e-05, -1.89506e-06, 1.22386e-07, -5.59579e-09, 0.0),
    22: (0.0, -5.3844e-05, 1.99109e-06, 1.38066e-07, -9.75255e-09, 2.45377e-10),
    23: (0.0, -2.29446e-04, 2.34629e-05, -1.00334e-06, 1.91791e-08, 0.0),
    24: (0.0, -4.71348e-04, 5.02491e-05, -2.88959e-06, 7.37692e-08, -8.16318e-10),
}  # fmt: skip


def rows(d3, d11, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (60.0, 1.0, (1.70311, 27.3)),  # 1
        (22.703, 7.53, (1.883, 40.8)),
        (148.659, d3, None),
        (34.746, 0.75, (1.92259, 28)),
        (9.57, 6.653, None),  # 5
        (-28.28, 0.5, (1.66233, 58.3)),
        (28.35, 0.313, None),
        (22.533, 2.836, (1.99, 19)),
        (-90.641, 1.169, None),
        (-32.271, 0.7, (1.8042, 46.5)),  # 10
        (-688.707, d11, None),
        (10.6, 2.436, (1.84413, 43)),
        (-347.124, 0.15, None),
        (9.259, 2.083, (1.53874, 73.4)),
        (75.019, 0.5, (1.76207, 24.4)),  # 15
        (6.391, 2.309, None),
        (INF, 2.193, None),  # 17: stop
        (-58.143, 0.5, (1.61462, 34.8)),
        (41.956, 0.15, None),
        (16.64, 1.966, (1.52501, 70.3)),  # 20
        (-20.281, d21, None),
        (10.401, 2.479, (1.52501, 70.3)),
        (50.11, d23, None),
        (11.941, 0.5, (1.74624, 25.1)),
        (8.995, 1.667, None),  # 25
        (INF, 0.75, (1.5168, 64.2)),
        (INF, 0.59, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274324B2/embodiment-5")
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
