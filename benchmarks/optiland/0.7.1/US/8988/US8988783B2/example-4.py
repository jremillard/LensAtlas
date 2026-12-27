"""US8988783B2/example-4: zoom lens, 14 elements, 12.24 to 39.2 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d10, d18, d21
    1: (12.24, 2.88, 44.39, 0.9821, 20.3546, 1.5, 6.2198),
    2: (21.83, 2.88, None, 5.0058, 6.714, 7.1013, 10.7835),
    3: (39.2, 2.88, None, 26.4528, 1.0026, 11.4467, 13.6202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.5174e-05, -4.1276e-08, -2.7763e-12, 1.5368e-13),
    5: (0.0466, -2.8486e-07, -4.267e-08, 1.2852e-09, -1.1918e-11),
    12: (-1.4129, -1.6864e-06, 5.9052e-08, -1.2963e-09, -1.7099e-12),
    13: (0.0, 3.2969e-05, 3.0465e-08, -1.2082e-09, -2.6665e-12),
    18: (-1.1239, 4.4785e-06, 5.3666e-09, 3.0467e-11, 3.5774e-13),
    19: (0.0, -5.4311e-06, 2.4674e-08, 7.9285e-10, -6.387e-12),
}  # fmt: skip


def rows(d3, d10, d18, d21):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (58.1051, 2.4, (1.92286, 18.9)),  # 1
        (43.3094, 7.144, (1.788, 47.37)),
        (189.346, d3, None),
        (196.1239, 1.5, (1.7432, 49.29)),
        (12.5, 8.295, None),  # 5
        (-23.1998, 1.2, (1.497, 81.54)),
        (23.1732, 4.491, (1.84666, 23.78)),
        (-64.5591, 1.555, None),
        (-22.5326, 1.1, (2.00069, 25.46)),
        (-42.2763, d10, None),  # 10
        (INF, 1.0, None),  # 11: stop
        (28.6099, 3.896, (1.58313, 59.38)),
        (-149.8082, 3.53, None),
        (75.1445, 4.091, (1.497, 81.54)),
        (-32.4822, 0.15, None),  # 15
        (43.0742, 1.0, (1.80518, 25.42)),
        (16.0902, 8.254, (1.497, 81.54)),
        (-25.9149, d18, None),
        (231.2549, 0.92, (1.8061, 40.88)),
        (13.3156, 1.736, (1.94595, 17.98)),  # 20
        (18.103, d21, None),
        (59.1969, 1.8, (1.92286, 18.9)),
        (40.2475, 5.903, (1.64, 60.08)),
        (-33.2831, 13.4609, None),
        (INF, 4.0, (1.51633, 64.14)),  # 25
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8988783B2/example-4")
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
