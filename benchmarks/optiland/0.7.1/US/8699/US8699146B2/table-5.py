"""US8699146B2/table-5: zoom lens, 9 elements, 5.1 to 49.46 mm, f/3.2 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d15, d19, d23
    1: (5.1, 3.2, 39.5, 0.587, 12.616, 3.66, 4.155, 0.593293),
    2: (16.0, 4.8, 13.8, 11.499, 5.501, 12.331, 3.378, 0.595803),
    3: (49.46, 6.1, 4.5, 22.268, 1.0, 18.801, 1.98, 0.598193),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.79e-04, -3.36e-05, 1.414e-06, -1.056e-07),
    10: (0.0, -3.184e-04, 7.217e-06, -1.672e-06, 0.0),
    12: (-1.0, -1.778e-04, 3.709e-05, -2.459e-05, 0.0),
    13: (0.0, 5.357e-05, -3.179e-04, 1.543e-05, 0.0),
    14: (0.0, 1.021e-03, -5.334e-04, 6.297e-05, 0.0),
    15: (0.0, 2.562e-03, -2.612e-04, 6.06e-05, 0.0),
    16: (0.0, 3.629e-04, -5.455e-05, 2.399e-06, -5.113e-08),
    17: (0.0, 6.367e-04, -9.717e-05, 4.576e-06, -7.296e-08),
    18: (0.0, 1.304e-04, -1.043e-05, 7.565e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d15, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (19.065, 0.9, (1.94594, 18)),  # 1
        (15.98, 0.54, None),
        (18.805, 2.936, (1.59282, 68.6)),
        (-301.798, d4, None),
        (339.395, 0.6, (1.83481, 42.7)),  # 5
        (6.038, 2.03, None),
        (178.633, 0.6, (1.618, 63.4)),
        (6.667, 0.1, None),
        (5.852, 1.85, (1.6355, 23.6)),
        (24.116, d10, None),  # 10
        (INF, 0.6, None),  # 11: stop
        (4.77, 1.95, (1.55332, 71.7)),
        (-12.33, 0.1, None),
        (13.982, 1.382, (1.60641, 27.2)),
        (4.47, d15, None),  # 15
        (22.022, 2.39, (1.54358, 55.7)),
        (-10.105, 0.07, None),
        (-9.48, 0.8, (1.60641, 27.2)),
        (-23.628, d19, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8699146B2/table-5")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
