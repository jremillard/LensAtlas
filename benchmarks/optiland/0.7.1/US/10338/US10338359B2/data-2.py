"""US10338359B2/data-2: zoom lens, 14 elements, 3.83 to 168.13 mm, f/1.73 to 5.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d17, d22, d24
    1: (3.83, 1.73, 41.0, 0.52, 33.63, 5.61, 1.39, 2.07, 4.11),
    2: (38.73, 2.97, None, 27.19, 6.96, 2.66, 0.77, 7.17, 2.57),
    3: (168.13, 5.14, None, 33.04, 1.11, 0.66, 2.02, 1.87, 8.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.771248, -2.09334e-05, -2.3203e-07, -1.6999e-09, -1.38448e-11),
    17: (0.0, 5.46054e-05, -4.79822e-07, 2.68075e-10, 0.0),
    21: (-0.449533, -9.73472e-05, -2.95376e-06, -5.87818e-08, 1.57735e-09),
    22: (0.0, -2.91512e-06, -4.21269e-06, 6.53932e-09, 0.0),
}  # fmt: skip


def rows(d7, d14, d15, d17, d22, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (65.363, 1.4, (1.85478, 24.8)),  # 1
        (39.383, 5.61, (1.497, 81.5)),
        (264.287, 0.15, None),
        (42.131, 3.48, (1.59522, 67.7)),
        (184.272, 0.1, None),  # 5
        (34.209, 2.78, (1.59522, 67.7)),
        (68.015, d7, None),
        (62.33, 0.65, (2.001, 29.1)),
        (7.085, 4.63, None),
        (-23.745, 1.95, (1.95906, 17.5)),  # 10
        (-9.79, 0.45, (1.883, 40.8)),
        (30.14, 0.09, None),
        (15.695, 1.2, (1.92286, 18.9)),
        (35.702, d14, None),
        (INF, d15, None),  # 15: stop
        (12.672, 5.08, (1.6935, 53.2)),
        (-29.444, d17, None),
        (10.161, 2.58, (1.48749, 70.2)),
        (105.544, 0.5, (2.001, 29.1)),
        (7.139, 2.27, None),  # 20
        (9.111, 3.66, (1.55332, 71.7)),
        (-12.79, d22, None),
        (-242.373, 0.4, (1.91082, 35.3)),
        (6.669, d24, None),
        (12.126, 2.64, (1.60342, 38)),  # 25
        (-14.973, 2.68, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338359B2/data-2")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
