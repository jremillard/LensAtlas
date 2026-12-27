"""US10451858B2/table-2: zoom lens, 15 elements, 10.3 to 67.9 mm, f/3.64 to 5.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d24, d26
    1: (10.29976, 3.64, 39.73502, 1.8, 25.02141, 4.80996, 5.25391, 13.250978),
    2: (39.99987, 5.06, None, 24.1811, 7.23672, 3.66893, 21.84636, 13.251483),
    3: (67.89953, 5.81, None, 32.41506, 2.58202, 5.14775, 28.4037, 13.251768),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.9998, 2.80199e-05, -2.77907e-07, 2.2472e-09, -8.56636e-12),
    13: (0.7623, -2.39838e-05, -7.89804e-08, 2.79454e-09, 0.0),
    21: (-1.1893, -9.56775e-06, -6.24519e-07, 1.01416e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (144.9435, 1.6, (1.84666, 23.8)),  # 1
        (57.9139, 4.6578, (1.6968, 55.52)),
        (-430.8049, 0.1, None),
        (49.1887, 3.5211, (1.6968, 55.52)),
        (158.0589, d5, None),  # 5
        (504.4641, 0.08, (1.56093, 36.64)),
        (234.1101, 1.0, (1.83481, 42.73)),
        (9.4881, 5.5305, None),
        (-17.0787, 0.9276, (1.741, 52.76)),
        (-1027.3916, 1.0145, None),  # 10
        (34.5727, 2.6835, (1.80809, 22.74)),
        (-53.1261, d12, None),
        (24.3966, 1.653, (1.58887, 61.13)),
        (296.0192, d14, None),
        (INF, 1.5, None),  # 15: stop
        (17.396, 0.9, (1.883, 40.66)),
        (11.0, 2.8505, (1.49782, 82.57)),
        (-48.0307, 1.5, None),
        (12.4669, 2.838, (1.48749, 70.32)),
        (-14.1721, 0.9, (1.85108, 40.12)),  # 20
        (-35.5823, 0.1, None),
        (19.0885, 0.9, (1.883, 40.66)),
        (7.1245, 1.8774, (1.62004, 36.4)),
        (8.9496, d24, None),
        (-30.0, 3.65, (1.6968, 55.52)),  # 25
        (-19.7882, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10451858B2/table-2")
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
