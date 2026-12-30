"""Zoom lens, 10 elements, 5.13 to 24.2 mm, f/3.51 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d19, d21
    1: (1.46154, 0.6, 9.64, 13.07, 2.7, 4.2),
    2: (2.26025, 5.4, 4.84, 7.09, 10.28, 2.6),
    3: (4.03333, 9.74, 0.5, 1.05, 16.33, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.18078e-05, -1.90391e-06, 8.99387e-08, -1.762e-09),
    6: (0.0, 7.65238e-05, -1.74543e-06, 8.30719e-08, -1.62841e-09),
    7: (0.0, 0.000278488, -1.18575e-05, 3.97423e-07, -6.09139e-09),
    8: (0.0, 1.31584e-05, -9.91138e-06, 1.93868e-07, 0.0),
    12: (0.0, 0.000289672, 2.36998e-06, 9.78844e-07, 0.0),
    13: (0.0, 0.000653762, 2.72922e-06, 1.51791e-06, 0.0),
    15: (0.0, -0.000112708, 7.45314e-06, -4.75456e-07, 2.59125e-08),
    16: (0.0, 0.000239159, 9.88823e-06, -6.26792e-07, 3.4565e-08),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-159.447, 0.8, 2.00069),  # 1
        (12.734, 1.85, None),
        (INF, 9.15, 1.90366),
        (INF, 0.2, None),
        (21.062, 2.8, 1.76802),  # 5
        (-14.867, d6, None),
        (-16.426, 0.69, 1.83481),
        (11.811, 0.44, None),
        (27.619, 1.4, 1.92286),
        (-25.129, 0.7, 1.883),  # 10
        (39.277, d11, None),
        (7.705, 1.04, 1.59551),
        (13.397, 0.66, None),
        (INF, d14, None),
        (8.505, 2.95, 1.497),  # 15
        (-17.023, 0.15, None),
        (9.405, 3.13, 1.757),
        (-24.712, 0.64, 2.0033),
        (5.684, d19, None),
        (9.391, 2.3, 1.52249),  # 20
        (38.786, d21, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7746562B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=41.35)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=18.995)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=8.855)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
