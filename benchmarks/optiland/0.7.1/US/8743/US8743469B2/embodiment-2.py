"""US8743469B2/embodiment-2: zoom lens, 24 elements, 8.9 to 1068 mm, f/1.8 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d10, d15, d18, d25
    1: (8.9, 1.8, 31.72, 2.9, 180.11, 101.65, 3.38),
    2: (97.0, 1.8, 3.25, 165.2, 4.84, 106.74, 11.25),
    3: (1068.0, 5.5, 0.3, 200.17, 4.17, 2.66, 81.04),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-124229.0, 2.90067e-07, -9.81776e-12, -5.64727e-14),
    20: (37.8386, 3.98687e-07, 1.73564e-11, 4.79169e-15),
    25: (-30.7345, -4.64714e-08, 3.29116e-11, -2.58957e-14),
}  # fmt: skip


def rows(d10, d15, d18, d25):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (6797.0, 6.0, (1.834, 37.2)),  # 1
        (367.805, 2.42, None),
        (379.349, 24.1, (1.43387, 95.1)),
        (-652.261, 26.83, None),
        (354.07, 20.99, (1.43387, 95.1)),  # 5
        (-1434.293, 0.25, None),
        (243.953, 19.68, (1.43387, 95.1)),
        (1387.395, 1.2, None),
        (202.636, 12.33, (1.497, 81.5)),
        (352.007, d10, None),  # 10
        (15000.0, 2.5, (2.0033, 28.3)),
        (45.832, 12.07, None),
        (-74.861, 2.2, (1.816, 46.6)),
        (59.421, 9.05, (1.95906, 17.5)),
        (-363.43, d15, None),  # 15
        (-94.807, 1.4, (1.883, 40.8)),
        (167.289, 3.11, (1.92286, 18.9)),
        (-1114.818, d18, None),
        (110.111, 14.0, (1.618, 63.3)),
        (-398.181, 0.5, None),  # 20
        (233.515, 12.05, (1.618, 63.3)),
        (-201.708, 0.2, None),
        (80.197, 2.5, (1.84666, 23.8)),
        (47.337, 24.09, (1.43875, 94.9)),
        (-275.299, d25, None),  # 25
        (INF, 3.08, None),  # 26: stop
        (-226.596, 2.0, (1.816, 46.6)),
        (35.122, 7.0, (1.84666, 23.8)),
        (187.471, 7.81, None),
        (-44.599, 2.0, (1.883, 40.8)),  # 30
        (169.074, 10.58, (1.62041, 60.3)),
        (-45.782, 15.88, None),
        (-200.0, 4.83, (1.58913, 61.1)),
        (-52.891, 9.81, None),
        (-559.275, 2.0, (1.883, 40.8)),  # 35
        (44.82, 11.02, (1.51823, 58.9)),
        (-105.068, 5.0, None),
        (-191.981, 9.38, (1.48749, 70.2)),
        (-29.504, 2.0, (1.883, 40.8)),
        (-74.257, 5.0, None),  # 40
        (95.4, 8.71, (1.53172, 48.8)),
        (-60.951, 10.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 15.03, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8743469B2/embodiment-2")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
