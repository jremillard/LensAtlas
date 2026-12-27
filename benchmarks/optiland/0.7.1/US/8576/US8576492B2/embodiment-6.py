"""US8576492B2/embodiment-6: zoom lens, 14 elements, 4.45 to 73.302 mm, f/3.44 to 6.14. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.45, 3.44047, 44.8967, 0.3, 19.2741, 2.4026, 5.4497, 0.498874),
    2: (18.0951, 4.99381, None, 12.5338, 6.3027, 10.8191, 3.9262, 0.494472),
    3: (73.3017, 6.13817, None, 24.2209, 0.8571, 13.5974, 6.1058, 0.452782),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    7: (0.0, -3.23786e-04, 3.66448e-05, -1.06013e-06, 1.00154e-08, 0.0, 0.0, 0.0),
    8: (0.0, -4.75344e-04, -1.50151e-05, 8.86557e-06, -7.66806e-07, 3.85951e-08, -8.58029e-10, 1.55704e-12),
    14: (0.0, -6.1761e-04, -1.27913e-05, -5.01159e-06, 3.57293e-07, -3.16898e-08, 0.0, 0.0),
    15: (0.0, -2.21972e-04, -1.71845e-05, -3.42507e-06, 1.05513e-07, -1.50385e-08, 0.0, 0.0),
    24: (0.0, 1.1428e-04, 1.52328e-05, -2.82688e-06, 1.17459e-07, -3.65809e-09, 0.0, 0.0),
    25: (0.0, 5.10887e-04, -1.82374e-05, -5.43331e-07, -2.93424e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (39.2525, 0.75, (1.84666, 23.8)),  # 1
        (26.1645, 0.01, (1.56732, 42.8)),
        (26.1645, 2.7677, (1.497, 81.6)),
        (-665.8708, 0.15, None),
        (24.0701, 1.8293, (1.618, 63.4)),  # 5
        (70.0862, d6, None),
        (81.2486, 0.3, (1.8047, 41)),
        (5.3648, 3.4849, None),
        (-8.4164, 0.3, (1.7725, 49.6)),
        (673.4142, 0.4216, None),  # 10
        (31.113, 1.1424, (1.94595, 18)),
        (-31.113, d12, None),
        (INF, 0.3, None),  # 13: stop
        (8.1262, 1.8734, (1.58332, 59.1)),
        (-15.3868, 0.9851, None),  # 15
        (8.6345, 1.8016, (1.5168, 64.2)),
        (-27.6469, 0.01, (1.56732, 42.8)),
        (-27.6469, 0.3, (1.90366, 31.3)),
        (6.4118, 0.4596, None),
        (20.1994, 1.1191, (1.5431, 56)),  # 20
        (-13.8801, d21, None),
        (67.4769, 0.3, (1.83481, 42.7)),
        (12.0436, d23, None),
        (9.1715, 1.8818, (1.5431, 56)),
        (-164.3047, 3.6407, None),  # 25
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8576492B2/embodiment-6")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
