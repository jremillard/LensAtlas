"""US10955647B2/embodiment-2: zoom lens, 28 elements, 8.2 to 820 mm, f/1.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d17, d23, d28
    1: (8.2, 1.8, 33.85, 3.56, 307.07, 3.67, 2.97),
    2: (25.93, 1.8, 11.98, 87.57, 181.12, 30.47, 18.11),
    3: (100.0, 1.8, 3.15, 154.05, 105.65, 12.94, 44.62),
    4: (340.0, 1.8, 0.93, 179.7, 51.08, 11.0, 75.5),
    5: (820.0, 4.3, 0.38, 188.5, 2.0, 18.86, 107.91),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    11: (0.0, 2.14525e-06, 0.0, -1.14922e-09, 0.0, 3.37674e-12, 0.0, -1.44191e-14, 0.0, 3.48099e-17, 0.0, -4.20399e-20, 0.0, 2.02538e-23),
    19: (0.0, 2.46871e-07, 0.0, 1.21262e-11, 0.0, -4.96845e-14, 0.0, 7.45438e-17, 0.0, -5.8456e-20, 0.0, 2.36171e-23, 0.0, -3.88796e-27),
    27: (0.0, -2.42211e-07, 0.0, 5.25725e-11, 0.0, -2.73066e-13, 0.0, 7.22228e-16, 0.0, -1.94127e-18, 7.16625e-20, -8.12554e-22, -3.67644e-24, 9.82588e-26),
}  # fmt: skip


def rows(d10, d17, d23, d28):
    """Surfaces 1 to 54: radius, thickness, (index, Abbe number)."""
    return [
        (1278.53, 5.5, (1.834, 37.2)),  # 1
        (312.679, 2.0, None),
        (313.847, 25.7, (1.43387, 95.1)),
        (-941.282, 24.86, None),
        (340.139, 18.51, (1.43387, 95.1)),  # 5
        (-4448.281, 0.11, None),
        (249.595, 19.33, (1.43387, 95.1)),
        (1753.032, 1.5, None),
        (186.464, 15.29, (1.43875, 94.7)),
        (393.411, d10, None),  # 10
        (-366.661, 2.2, (2.0033, 28.3)),
        (36.018, 13.67, None),
        (-37.676, 1.45, (1.74951, 35.3)),
        (85.698, 10.52, (1.92286, 18.9)),
        (-45.768, 1.48, None),  # 15
        (-38.854, 2.0, (1.9165, 31.6)),
        (-69.497, d17, None),
        (115.664, 10.68, (1.72916, 54.7)),
        (-794.336, 9.75, None),
        (215.319, 10.55, (1.497, 81.5)),  # 20
        (-220.582, 0.2, None),
        (196.798, 2.6, (1.85478, 24.8)),
        (83.688, d23, None),
        (89.063, 14.74, (1.43875, 94.7)),
        (-193.667, 2.5, (1.85478, 24.8)),  # 25
        (-330.671, 2.15, None),
        (-539.234, 5.45, (1.60311, 60.6)),
        (-164.58, d28, None),
        (INF, 5.19, None),  # 29: stop
        (-121.299, 1.4, (1.83481, 42.7)),  # 30
        (62.904, 0.5, None),
        (39.779, 5.02, (1.8081, 22.8)),
        (-2286.796, 3.41, None),
        (-62.539, 1.4, (1.883, 40.8)),
        (-101.022, 4.66, None),  # 35
        (-247.264, 1.5, (1.83481, 42.7)),
        (54.704, 2.39, (1.72825, 28.5)),
        (69.615, 4.73, None),
        (-53.326, 1.5, (1.9165, 31.6)),
        (-72.915, 4.44, (1.51742, 52.4)),  # 40
        (-30.226, 5.64, None),
        (-52.233, 2.06, (1.6398, 34.5)),
        (-55.982, 1.7, None),
        (504.705, 1.5, (1.883, 40.8)),
        (38.378, 6.08, (1.43875, 94.7)),  # 45
        (-110.391, 0.2, None),
        (58.919, 7.58, (1.51633, 64.1)),
        (-31.931, 1.5, (1.9165, 31.6)),
        (-85.507, 0.2, None),
        (89.707, 5.31, (1.58144, 40.8)),  # 50
        (-60.795, 5.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 13.29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10955647B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
