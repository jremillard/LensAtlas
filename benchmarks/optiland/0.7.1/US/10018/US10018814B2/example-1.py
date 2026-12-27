"""US10018814B2/example-1: zoom lens, 20 elements, 24.7 to 82.45 mm, f/2.88 to 4.12. Optiland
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
    1: (24.7, 2.88, 41.2, 1.5, 23.482, 9.245, 2.0, 25.126),
    2: (49.5, 3.61, None, 14.321, 6.878, 7.876, 8.505, 34.23),
    3: (82.45, 4.12, None, 30.131, 1.5, 9.245, 8.562, 43.854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.00626e-05, -2.34691e-08, 4.64513e-11, -8.81427e-14, 1.221e-16),
    14: (0.0, -5.05678e-06, -8.17158e-09, -3.38974e-11, 0.0, 0.0),
    15: (0.0, -8.97022e-06, -1.67376e-09, -7.29023e-12, 0.0, 0.0),
    31: (0.0, 1.1215e-06, -1.21533e-08, 6.82916e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d28, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (381.35819, 2.0, (1.92286, 20.9)),  # 1
        (118.42462, 5.839, (1.59319, 67.9)),
        (-500.0, 0.1, None),
        (51.34579, 5.946, (1.755, 52.3)),
        (140.29515, d5, None),  # 5
        (153.53752, 0.1, (1.56093, 36.6)),
        (100.88513, 1.25, (1.83481, 42.7)),
        (15.12764, 9.324, None),
        (-29.69865, 1.0, (1.804, 46.6)),
        (-197.12774, 0.1, None),  # 10
        (127.34178, 5.891, (1.80809, 22.7)),
        (-24.40815, 0.725, None),
        (-21.03104, 1.2, (1.88202, 37.2)),
        (-47.84526, d14, None),
        (104.68107, 2.068, (1.72903, 54)),  # 15
        (-238.15028, 1.0, None),
        (INF, 1.0, None),  # 17: stop
        (33.71098, 1.0, (1.71999, 50.3)),
        (21.08311, 5.564, (1.49782, 82.6)),
        (-287.3208, 0.1, None),  # 20
        (44.42896, 4.104, (1.48749, 70.3)),
        (-74.98744, 0.1, None),
        (93.37205, 4.53, (1.95, 29.4)),
        (-30.50479, 1.0, (1.79504, 28.7)),
        (21.31099, d25, None),  # 25
        (42.79038, 5.914, (1.58313, 59.4)),
        (-19.56656, 1.0, (1.79504, 28.7)),
        (-36.93977, d28, None),
        (-157.49872, 3.569, (1.84666, 23.8)),
        (-23.26034, 1.0, (1.76802, 49.2)),  # 30
        (33.47331, 3.639, None),
        (32.59617, 9.754, (1.49782, 82.6)),
        (-21.57307, 1.578, None),
        (-20.70024, 1.35, (1.90366, 31.3)),
        (-59.06966, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10018814B2/example-1")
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
