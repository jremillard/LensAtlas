"""US11209610B2/example-5: zoom lens, 20 elements, 102.69 to 195.11 mm, f/4.5 to 4.49. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18
    1: (102.69, 4.5, 14.5, 1.25, 18.56, 18.6),
    2: (154.03, 4.5, None, 17.35, 9.94, 11.13),
    3: (195.11, 4.49, None, 24.36, 2.78, 11.28),
}

ASPHERES = {  # surface: K, A4, A5, ... A12
    34: (0.0, 2.1954539e-06, 1.1109228e-07, 4.2879779e-08, 3.3513773e-09, -2.9918344e-10, 7.5760478e-13, 9.2080981e-15, 4.4439769e-15, 6.0010238e-16),
    35: (0.0, 1.346385e-06, 3.5073631e-07, 3.4558044e-08, -2.0582225e-09, 8.8291486e-11, 4.8352673e-12, -1.0842352e-12, 2.7277454e-14, 5.8234863e-16),
}  # fmt: skip


def rows(d5, d13, d18):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (113.6839, 1.57, (1.801, 34.97)),  # 1
        (58.2421, 9.799, (1.497, 81.54)),
        (-4987.9815, 0.1, None),
        (62.6936, 7.7148, (1.497, 81.54)),
        (-9825.6665, d5, None),  # 5
        (108.9096, 7.6001, (1.801, 34.97)),
        (-55.2416, 1.1193, (1.7432, 49.34)),
        (27.7422, 6.0621, None),
        (-357.1429, 1.0193, (1.497, 81.54)),
        (28.6979, 7.0001, (1.90366, 31.31)),  # 10
        (112.8186, 5.5898, None),
        (-40.8315, 0.94, (1.91082, 35.25)),
        (-221.9512, d13, None),
        (-902.3541, 2.3, (1.95906, 17.47)),
        (-113.0928, 0.1926, None),  # 15
        (-2440.3427, 3.9679, (1.6516, 58.55)),
        (-42.9882, 0.8001, (1.95906, 17.47)),
        (-81.2448, d18, None),
        (INF, 0.5, None),  # 19: stop
        (25.0349, 6.8234, (1.43875, 94.66)),  # 20
        (-645.0842, 0.2889, None),
        (34.0639, 3.7209, (1.603, 65.44)),
        (111.6012, 1.0306, None),
        (-445.2607, 0.8865, (1.804, 46.58)),
        (16.6133, 7.2904, (1.497, 81.54)),  # 25
        (218.8461, 4.3, None),
        (61.8046, 4.739, (1.85896, 22.73)),
        (-36.6671, 0.6992, (1.741, 52.64)),
        (53.6615, 1.2004, None),
        (-331.0413, 0.6799, (1.95906, 17.47)),  # 30
        (50.3116, 9.5643, None),
        (43.8009, 8.0493, (1.60342, 38.03)),
        (-40.8786, 6.3553, None),
        (-24.2399, 1.5, (1.80139, 45.45)),
        (-57.117, 57.4336, None),  # 35
        (INF, 3.2, (1.5168, 64.2)),
        (INF, 1.069, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11209610B2/example-5")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
