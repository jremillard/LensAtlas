"""US9348125B2/embodiment-1: zoom lens, 13 elements, 1 to 2.637 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d11, d13, d16, d21, d23, d25
    1: (1.0001, 2.91284, 43.9473, 2.0578, 0.1054, 0.1197, 0.3198, 0.1818, 0.3196, 0.5137),
    2: (1.6243, 2.9195, None, 0.8132, 0.1931, 0.1595, 0.1924, 0.1143, 0.3602, 0.942),
    3: (2.6368, 2.91362, None, 0.04, 0.3855, 0.1194, 0.04, 0.1317, 0.7978, 1.0885),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.60561e-01, 2.87001e-01, -1.77633e-01, 1.96458e-02),
    4: (0.0, -1.81024e-01, 2.84476e-01, -1.95221e-01, 1.22455e-02),
    15: (0.0, 4.46272e-02, -5.19709e-02, 0.0, 0.0),
    20: (0.0, -4.45688e-01, 5.331e-01, -3.87056e+00, 8.72362e+00),
    22: (0.0, -3.72704e-01, 6.74732e-02, 0.0, 0.0),
    23: (0.0, -4.00437e-01, 2.49915e-01, 2.89334e-01, -7.26838e-01),
}  # fmt: skip


def rows(d6, d11, d13, d16, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (16.3323, 0.1002, (1.713, 53.9)),  # 1
        (1.1822, 0.4521, None),
        (13.9586, 0.0801, (1.5176, 63.5)),
        (3.3613, 0.0582, None),
        (3.9448, 0.1482, (1.84666, 23.8)),  # 5
        (15.9251, d6, None),
        (2.2361, 0.1502, (1.8042, 46.5)),
        (46.6324, 0.008, None),
        (1.3571, 0.0481, (1.68893, 31.2)),
        (0.8454, 0.4149, (1.59282, 68.6)),  # 10
        (-5.6178, d11, None),
        (-3.2166, 0.0401, (1.71736, 29.5)),
        (-141.5039, d13, None),
        (INF, 0.0801, None),  # 14: stop
        (-7.4149, 0.0401, (1.5176, 63.5)),  # 15
        (2.0317, d16, None),
        (1.1269, 0.0321, (1.80518, 25.5)),
        (0.8168, 0.2167, (1.59282, 68.6)),
        (-3.2497, 0.008, None),
        (2.4404, 0.0401, (1.5176, 63.5)),  # 20
        (2.9672, d21, None),
        (-8.9603, 0.0401, (1.80998, 40.9)),
        (1.2281, d23, None),
        (2.6839, 0.1364, (1.84666, 23.8)),
        (232.1024, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9348125B2/embodiment-1")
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
