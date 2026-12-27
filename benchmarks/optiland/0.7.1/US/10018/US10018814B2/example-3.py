"""US10018814B2/example-3: zoom lens, 21 elements, 24.7 to 82.45 mm, f/2.88 to 4.17. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d28, d35
    1: (24.7, 2.88, 41.2, 1.5, 23.612, 9.104, 2.0, 1.602),
    2: (49.5, 3.69, None, 13.708, 6.595, 7.953, 8.603, 11.192),
    3: (82.45, 4.17, None, 30.328, 1.5, 9.104, 8.304, 21.108),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.98249e-06, -1.35472e-08, 2.33425e-11, -4.97934e-14, 6.8033e-17),
    14: (0.0, -6.91076e-06, -9.38363e-09, -3.61645e-11, 0.0, 0.0),
    15: (0.0, -8.54887e-06, -1.66295e-09, -2.556e-12, 0.0, 0.0),
    31: (0.0, 9.30632e-07, -1.25999e-08, 6.47905e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d28, d35):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (401.00863, 2.0, (1.92286, 20.9)),  # 1
        (121.16792, 5.742, (1.59319, 67.9)),
        (-500.0, 0.1, None),
        (52.80844, 5.796, (1.755, 52.3)),
        (147.40686, d5, None),  # 5
        (108.54719, 0.1, (1.56093, 36.6)),
        (99.55361, 1.25, (1.83481, 42.7)),
        (15.35689, 9.477, None),
        (-34.05998, 1.0, (1.804, 46.6)),
        (2673.6598, 0.729, None),  # 10
        (251.58062, 5.749, (1.80809, 22.7)),
        (-24.57937, 0.829, None),
        (-21.23925, 1.2, (1.88202, 37.2)),
        (-41.22866, d14, None),
        (86.90278, 2.077, (1.72903, 54)),  # 15
        (-447.48345, 1.0, None),
        (INF, 1.0, None),  # 17: stop
        (33.03101, 1.012, (1.71999, 50.3)),
        (19.9901, 5.93, (1.49782, 82.6)),
        (-183.2219, 0.1, None),  # 20
        (37.75493, 4.2, (1.48749, 70.3)),
        (-92.50584, 0.1, None),
        (79.05844, 4.581, (1.95, 29.4)),
        (-30.34409, 1.0, (1.79504, 28.7)),
        (19.34777, d25, None),  # 25
        (42.98351, 5.284, (1.58313, 59.4)),
        (-22.08681, 1.0, (1.79504, 28.7)),
        (-42.74259, d28, None),
        (-142.46452, 3.388, (1.84666, 23.8)),
        (-24.56214, 1.0, (1.76801, 49.2)),  # 30
        (34.56633, 4.383, None),
        (34.09549, 10.068, (1.49782, 82.6)),
        (-22.62444, 2.036, None),
        (-21.66642, 1.35, (1.90366, 31.3)),
        (-72.61079, d35, None),  # 35
        (211.4, 2.805, (1.755, 52.3)),
        (INF, 18.993, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10018814B2/example-3")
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
