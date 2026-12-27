"""US10838181B2/example-2: zoom lens, 28 elements, 4.668 to 58.586 mm, f/1.87 to 2.66. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34

POSITIONS = {  # focal length, F-number, d21, d30, d33
    1: (4.668, 1.87, 0.661, 45.56, 9.331),
    2: (58.586, 2.66, 47.937, 5.895, 1.72),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 2.4267425e-06, -7.0134118e-10, 1.7659461e-13, -1.879004e-17, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -9.4010461e-07, 2.1294412e-12, -1.0611618e-12, 8.7245246e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 1.220791e-06, 6.6102882e-10, -6.2782193e-12, 2.8898205e-14, -8.245039e-17, 1.4567312e-19, -1.5556161e-22, 9.1970237e-26, -2.3101539e-29),
    35: (0.0, -2.7759711e-06, 5.5199911e-10, 1.5653845e-11, -2.1119134e-13, 1.5581148e-15, -6.8216783e-18, 1.7393773e-20, -2.3776476e-23, 1.343406e-26),
}  # fmt: skip


def rows(d21, d30, d33):
    """Surfaces 1 to 54: radius, thickness, (index, Abbe number)."""
    return [
        (476.51977, 3.0, (1.834, 37.16)),  # 1
        (32.8658, 17.078, None),
        (105.85713, 2.0, (1.43875, 94.66)),
        (60.18363, 13.477, None),
        (-70.32843, 1.89, (1.95375, 32.32)),  # 5
        (-218.63604, 0.3, None),
        (129.98129, 6.561, (1.85478, 24.8)),
        (-315.95408, 0.75, None),
        (-12078.01625, 6.852, (1.55032, 75.5)),
        (-89.07884, 5.788, None),  # 10
        (142.53045, 6.565, (1.43875, 94.66)),
        (-200.49676, 6.29, None),
        (-58.67961, 1.8, (1.762, 40.1)),
        (-82.49879, 0.12, None),
        (320.62868, 1.8, (1.95375, 32.32)),  # 15
        (74.84878, 16.55, (1.43875, 94.66)),
        (-52.07082, 0.12, None),
        (154.29349, 8.462, (1.43387, 95.18)),
        (-98.11492, 0.12, None),
        (57.54702, 4.257, (1.72916, 54.68)),  # 20
        (98.10885, d21, None),
        (42.38795, 0.8, (2.001, 29.13)),
        (15.96569, 4.677, None),
        (-34.55337, 0.8, (1.90043, 37.37)),
        (37.86161, 5.494, (1.80518, 25.42)),  # 25
        (-17.02073, 0.81, (1.755, 52.32)),
        (87.47896, 0.12, None),
        (34.76891, 5.541, (1.6727, 32.1)),
        (-18.70119, 0.8, (1.95375, 32.32)),
        (-81.54672, d30, None),  # 30
        (-34.43854, 0.81, (1.741, 52.64)),
        (65.54307, 2.307, (1.85896, 22.73)),
        (-748.1179, d33, None),
        (INF, 1.477, None),  # 34: stop
        (77.39278, 5.819, (1.83481, 42.72)),  # 35
        (-58.35191, 0.12, None),
        (601.74223, 4.453, (1.51823, 58.9)),
        (-38.66198, 1.0, (1.95375, 32.32)),
        (-123.5071, 36.404, None),
        (578.11412, 4.655, (1.89286, 20.36)),  # 40
        (-63.49414, 0.312, None),
        (48.67612, 5.891, (1.6779, 55.34)),
        (-46.03693, 1.0, (1.95375, 32.32)),
        (25.59258, 1.457, None),
        (28.79385, 8.428, (1.55032, 75.5)),  # 45
        (-25.99133, 1.0, (1.95375, 32.32)),
        (-142.64072, 0.12, None),
        (81.46972, 5.565, (1.55332, 71.68)),
        (-35.70397, 0.2, None),
        (INF, 1.0, (1.51633, 64.14)),  # 50
        (INF, 4.94, None),
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10838181B2/example-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 49, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[48:-1])
    )
print(json.dumps(out))
