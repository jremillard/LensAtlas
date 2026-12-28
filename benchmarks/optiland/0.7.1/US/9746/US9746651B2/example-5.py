"""US9746651B2/example-5: zoom lens, 18 elements, 1 to 31.003 mm, f/1.6 to 4.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d17, d25, d27, d29
    1: (1.0, 1.60107, 31.6538, 0.0545, 5.3779, 1.2829, 0.2119, 1.9398, 0.3929),
    2: (5.568, 3.60524, 6.4674, 3.4792, 1.9533, 0.3799, 1.1148, 1.8501, 0.4826),
    3: (31.0028, 4.70659, 1.1958, 5.1538, 0.2786, 1.2829, 0.2119, 0.3294, 2.0034),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 1.07881e-01, -8.27841e-02, 2.3927e-02),
    12: (0.0, 1.10158e-01, -8.06112e-02, 2.7114e-02),
    20: (0.0, 4.83931e-03, -1.81654e-03, -2.86284e-04),
    24: (0.0, -1.75069e-02, 8.34652e-04, 1.24945e-05),
    25: (0.0, 1.35858e-02, -1.84514e-03, 4.00263e-04),
}  # fmt: skip


def rows(d8, d16, d17, d25, d27, d29):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (14.1455, 0.3179, (1.80518, 25.5)),  # 1
        (8.4153, 0.0021, (1.56732, 42.8)),
        (8.4153, 1.2581, (1.437, 95.1)),
        (-59.048, 0.0424, None),
        (7.8734, 0.9394, (1.497, 81.6)),  # 5
        (42.2818, 0.0424, None),
        (5.781, 0.7776, (1.59282, 68.6)),
        (11.8873, d8, None),
        (5.6649, 0.1483, (2.001, 29.1)),
        (1.4904, 0.9465, None),  # 10
        (-2.5733, 0.1271, (1.85135, 40.1)),
        (5.7773, 0.059, None),
        (2.7453, 0.687, (1.95906, 17.5)),
        (-3.755, 0.0021, (1.56732, 42.8)),
        (-3.755, 0.106, (2.00069, 25.5)),  # 15
        (12.3382, d16, None),
        (INF, d17, None),  # 17: stop
        (7.1836, 0.6193, (1.69895, 30)),
        (-5.8932, 0.623, None),
        (-2.901, 0.1433, (2.0196, 21.5)),  # 20
        (-11.4596, 0.0021, (1.56732, 42.8)),
        (-11.4596, 0.5592, (1.497, 81.6)),
        (-4.5839, 0.0424, None),
        (3.3646, 1.3022, (1.55332, 71.7)),
        (-2.5632, d25, None),  # 25
        (16.2369, 0.136, (1.91082, 35.2)),
        (7.1498, d27, None),
        (10.2001, 0.106, (2.00069, 25.5)),
        (1.8686, d29, None),
        (2.4288, 0.508, (1.8061, 33.3)),  # 30
        (-13.9329, 0.2119, None),
        (INF, 0.3179, (1.5168, 64.2)),
        (INF, 0.8457, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9746651B2/example-5")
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
