"""US9134517B2/example-6: zoom lens, 13 elements, 12.62 to 100.95 mm, f/3.93 to 6.52. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d24
    1: (12.62, 3.93, 45.77, 0.5, 26.45, 3.5, 3.0),
    2: (35.14, 5.89, None, 12.28, 9.59, 8.17, 15.01),
    3: (100.95, 6.52, None, 37.07, 1.5, 11.07, 15.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.153, -2.10594e-05, -2.68527e-07, 3.31699e-10),
    10: (0.0, -4.55193e-05, -2.8031e-07, 7.62992e-10),
    16: (-1.195, 2.63742e-05, 2.92325e-07, 5.80409e-10),
    17: (0.0, 6.9183e-05, 7.25599e-08, 3.6852e-10),
    23: (0.0, -2.50218e-05, 1.97337e-07, 2.7125e-09),
}  # fmt: skip


def rows(d6, d14, d20, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (70.0, 2.1, (1.80518, 25.42)),  # 1
        (45.071, 0.2, None),
        (45.614, 5.1, (1.497, 81.61)),
        (271.987, 0.15, None),
        (43.289, 3.91, (1.64, 60.08)),  # 5
        (159.86, d6, None),
        (98.029, 0.9, (1.91082, 35.25)),
        (11.33, 6.12, None),
        (-27.731, 1.0, (1.85135, 40.1)),
        (-151.182, 0.5, None),  # 10
        (80.927, 2.64, (1.94595, 17.98)),
        (-40.912, 1.47, None),
        (-18.168, 0.9, (1.816, 46.62)),
        (-33.48, d14, None),
        (INF, 1.0, None),  # 15: stop
        (13.06, 3.2, (1.58313, 59.38)),
        (-36.965, 3.8, None),
        (39.969, 0.9, (1.90366, 31.32)),
        (8.912, 3.8, (1.51823, 58.9)),
        (-20.173, d20, None),  # 20
        (-157.178, 1.0, (1.6968, 55.53)),
        (19.408, 1.5, None),
        (91.034, 1.12, (1.52542, 55.78)),
        (26.894, d24, None),
        (179.631, 4.74, (1.497, 81.61)),  # 25
        (-22.953, 12.84, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9134517B2/example-6")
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
