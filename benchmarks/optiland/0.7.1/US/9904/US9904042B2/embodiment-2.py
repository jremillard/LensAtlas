"""US9904042B2/embodiment-2: zoom lens, 13 elements, 3.71 to 207.667 mm, f/2.9 to 6.1. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25, d27, d29
    1: (3.7099, 2.90017, 47.5874, 0.5, 38.0, 1.7974, 2.0026, 2.0, 4.9383, 0.872461),
    2: (27.7639, 5.35598, None, 38.0, 9.5098, 14.6317, 8.0931, 5.0, 1.3142, 0.874691),
    3: (207.667, 6.09833, None, 65.6266, 1.5, 23.2941, 2.9963, 16.9543, 1.0, 0.8319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.43019e-04, 2.7447e-06, -7.80981e-08, 5.36677e-10),
    10: (0.0, 1.29417e-04, 7.19533e-07, -5.80983e-08, 4.77012e-10),
    16: (0.0, -1.56386e-04, -7.8842e-07, 1.88743e-09, -2.53388e-10),
    26: (0.0, -4.14955e-04, 1.61134e-05, -2.07107e-07, 4.36533e-09),
    27: (0.0, -1.54889e-04, 1.99095e-05, -1.0251e-07, -6.16053e-10),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25, d27, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (104.4508, 1.35, (1.8061, 33.3)),  # 1
        (50.9058, 0.01, (1.56732, 42.8)),
        (50.9058, 4.8262, (1.497, 81.6)),
        (-543.0874, 0.2, None),
        (46.8261, 3.4608, (1.59282, 68.6)),  # 5
        (152.6114, d6, None),
        (133.5365, 0.7, (1.8042, 46.5)),
        (8.4934, 5.8115, None),
        (-13.8364, 0.7, (1.772, 50)),
        (63.8311, 0.4206, None),  # 10
        (29.3574, 1.9542, (1.94595, 18)),
        (-70.1578, d12, None),
        (INF, 0.5, None),  # 13: stop
        (11.4905, 2.1537, (1.62041, 60.3)),
        (100.0, 4.0384, None),  # 15
        (15.4689, 3.4435, (1.55332, 71.7)),
        (-11.0751, 0.01, (1.56732, 42.8)),
        (-11.0751, 0.5, (1.8061, 33.3)),
        (17.0228, 0.9652, None),
        (361.7592, 1.7625, (1.5441, 56.1)),  # 20
        (-14.3037, d21, None),
        (17.3151, 1.1123, (1.5441, 56.1)),
        (82.7879, d23, None),
        (-27.7067, 0.5, (1.497, 81.6)),
        (12.2595, d25, None),  # 25
        (26.3322, 2.56, (1.5441, 56.1)),
        (-10.8175, d27, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9904042B2/embodiment-2")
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
