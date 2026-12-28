"""US12013520B2/embodiment-3: zoom lens, 24 elements, 5.3 to 100.58 mm, f/1.9 to 3.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d17, d24, d27, d32
    1: (5.3, 1.9, 46.04, 0.7, 28.81, 20.6, 7.65),
    2: (25.0, 1.89, 12.41, 30.44, 2.69, 22.13, 2.49),
    3: (100.58, 3.1, 3.13, 39.11, 6.23, 1.68, 10.73),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-0.452219, 1.17095e-06, 1.21329e-06, -1.41365e-07, 9.87613e-09, -1.29221e-10, -1.47445e-11, 6.83874e-13, -6.93027e-15, -1.16326e-16, -3.69528e-20, 6.77754e-20, 7.4752e-22, -4.6317e-23, 4.00807e-25),
    8: (0.259323, 6.91393e-07, 1.13068e-06, 2.23698e-08, -4.88707e-09, 4.76101e-10, -2.42587e-11, 5.7837e-13, 1.27786e-15, -3.14919e-16, -1.07902e-18, 2.42327e-19, -1.40515e-22, -1.38786e-22, 1.7262e-24),
    18: (-2.0, 6.61804e-06, 1.66427e-05, 2.51439e-07, -6.46217e-07, 1.93448e-07, -2.94877e-08, 2.33636e-09, -4.51699e-11, -1.63785e-11, 3.79254e-12, -3.50133e-13, -6.46435e-15, 2.94985e-15, -1.2591e-16),
    28: (2.00005, 0.0, -4.95184e-06, 0.0, 1.21034e-09, 0.0, -3.20424e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d17, d24, d27, d32):
    """Surfaces 1 to 46: radius, thickness, (index, Abbe number)."""
    return [
        (221.569, 2.7, (1.801, 35)),  # 1
        (39.441, 26.41, None),
        (-88.129, 2.1, (1.804, 46.5)),
        (435.96, 0.15, None),
        (112.239, 6.04, (1.92286, 20.9)),  # 5
        (352.507, 3.0, None),
        (98.692, 13.4, (1.497, 81.5)),
        (-94.21, 6.07, None),
        (125.903, 4.56, (1.43387, 95.1)),
        (353.831, 0.2, None),  # 10
        (121.369, 2.0, (1.7888, 28.4)),
        (46.914, 17.2, (1.43875, 94.7)),
        (-175.302, 0.3, None),
        (234.389, 7.97, (1.43387, 95.1)),
        (-114.574, 0.29, None),  # 15
        (60.208, 8.7, (1.76385, 48.5)),
        (542.213, d17, None),
        (909.225, 0.95, (2.001, 29.1)),
        (13.33, 4.18, None),
        (-67.923, 5.74, (1.85896, 22.7)),  # 20
        (-11.307, 0.7, (1.883, 40.8)),
        (64.336, 0.3, None),
        (27.692, 3.39, (1.6398, 34.5)),
        (-132.109, d24, None),
        (-29.079, 0.8, (1.755, 52.3)),  # 25
        (41.007, 2.66, (1.85478, 24.8)),
        (-550.49, d27, None),
        (54.252, 5.22, (1.59522, 67.7)),
        (-86.8, 0.2, None),
        (375.65, 4.85, (1.56732, 42.8)),  # 30
        (-35.457, 1.0, (1.8919, 37.1)),
        (-81.405, d32, None),
        (INF, 40.8, None),  # 33: stop
        (290.455, 4.8, (1.80518, 25.4)),
        (-90.341, 0.48, None),  # 35
        (61.984, 0.9, (1.883, 40.8)),
        (19.854, 4.75, (1.51633, 64.1)),
        (48.192, 0.2, None),
        (28.815, 9.06, (1.43875, 94.7)),
        (-27.155, 0.9, (2.001, 29.1)),  # 40
        (-110.176, 0.5, None),
        (64.771, 5.91, (1.48749, 70.2)),
        (-36.956, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),  # 45
        (INF, 7.41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12013520B2/embodiment-3")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
