"""US12013520B2/embodiment-4: zoom lens, 23 elements, 5.4 to 99.99 mm, f/1.9 to 3.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d15, d22, d25, d30
    1: (5.4, 1.9, 45.51, 0.82, 37.02, 14.42, 8.88),
    2: (25.0, 1.89, 12.41, 36.08, 3.68, 18.06, 3.33),
    3: (99.99, 3.1, 3.15, 47.71, 4.32, 1.69, 7.43),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-1.99998, -2.45177e-06, 1.84824e-06, -1.61379e-07, 1.05235e-08, -1.54971e-10, -1.41804e-11, 6.86524e-13, -7.09805e-15, -1.1869e-16, -7.50533e-21, 6.8839e-20, 7.59886e-22, -4.7061e-23, 4.07039e-25),
    8: (1.58548, -6.42023e-07, 1.17726e-06, 1.5096e-08, -4.7626e-09, 4.76946e-10, -2.46605e-11, 5.87253e-13, 1.17531e-15, -3.04441e-16, -1.23118e-18, 2.33317e-19, -6.74688e-23, -1.30959e-22, 1.59805e-24),
    16: (1.99943, -3.08543e-06, 1.88698e-05, -4.00118e-06, 7.93011e-07, -7.69517e-08, -7.12182e-09, 3.05155e-09, -2.17118e-10, -2.76886e-11, 5.21845e-12, -2.3134e-13, -9.55138e-15, 1.33233e-15, -4.11689e-17),
    26: (-0.0470509, 0.0, -4.21e-06, 0.0, 2.925e-09, 0.0, -2.03339e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d22, d25, d30):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (253.834, 2.7, (1.801, 35)),  # 1
        (37.758, 26.22, None),
        (-86.373, 2.1, (1.788, 47.4)),
        (-350.556, 0.15, None),
        (104.311, 4.65, (1.92286, 20.9)),  # 5
        (233.221, 2.82, None),
        (105.293, 11.08, (1.497, 81.5)),
        (-123.738, 8.05, None),
        (129.464, 2.0, (1.8, 29.8)),
        (49.12, 16.84, (1.43875, 94.7)),  # 10
        (-143.193, 0.3, None),
        (129.175, 11.68, (1.43387, 95.1)),
        (-89.896, 0.3, None),
        (74.336, 6.1, (1.76385, 48.5)),
        (317.182, d15, None),  # 15
        (924.043, 0.95, (2.001, 29.1)),
        (14.807, 4.02, None),
        (-87.001, 6.09, (1.85896, 22.7)),
        (-11.994, 0.7, (1.883, 40.8)),
        (84.833, 0.3, None),  # 20
        (28.554, 2.79, (1.6727, 32.1)),
        (265.488, d22, None),
        (-30.295, 0.8, (1.755, 52.3)),
        (38.949, 2.71, (1.85478, 24.8)),
        (4647.418, d25, None),  # 25
        (58.328, 5.0, (1.64, 60.1)),
        (-97.983, 0.2, None),
        (-501.315, 5.17, (1.54814, 45.8)),
        (-30.559, 1.0, (2.001, 29.1)),
        (-46.057, d30, None),  # 30
        (INF, 42.58, None),  # 31: stop
        (86.259, 3.09, (1.80518, 25.4)),
        (-185.369, 2.42, None),
        (92.317, 0.9, (1.8919, 37.1)),
        (20.906, 4.82, (1.51633, 64.1)),  # 35
        (54.432, 0.3, None),
        (33.396, 8.74, (1.43875, 94.7)),
        (-26.488, 0.9, (2.001, 29.1)),
        (-76.82, 0.46, None),
        (68.713, 5.87, (1.48749, 70.2)),  # 40
        (-37.317, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12013520B2/embodiment-4")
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
