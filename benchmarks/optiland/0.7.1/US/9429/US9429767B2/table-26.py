"""US9429767B2/table-26: zoom lens, 9 elements, 4.81 to 11.4 mm, f/2.44 to 3.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18, d24
    1: (4.81, 2.44, 38.32, 9.184, 1.0, 2.0, 0.374115),
    2: (8.2, 3.31, 24.69, 4.577, 2.123, 5.485, 0.371015),
    3: (11.4, 3.93, 18.28, 1.965, 4.295, 5.924, 0.369762),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.46163e-04, 5.99875e-06, -7.07285e-08),
    2: (0.0, -2.70938e-04, -6.26339e-08, 2.12433e-08),
    10: (0.0, -5.21061e-04, -4.32213e-06, -1.20903e-07),
    11: (0.0, 5.99071e-04, -5.99544e-06, 2.12931e-07),
    19: (0.0, 5.08712e-04, -2.32495e-05, 6.10136e-07),
    20: (0.0, 5.26876e-04, -2.56073e-05, 5.83607e-07),
}  # fmt: skip


def rows(d8, d16, d18, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (49.111, 0.5, (1.59201, 67)),  # 1
        (5.388, 1.887, None),
        (INF, 6.591, (1.83481, 42.7)),
        (INF, 0.58, None),
        (-11.939, 0.5, (1.48749, 70.4)),  # 5
        (9.54, 0.133, None),
        (10.29, 1.067, (2.001, 29.1)),
        (28.484, d8, None),
        (INF, 0.0, None),  # 9: stop
        (5.817, 2.355, (1.55332, 71.7)),  # 10
        (-10.787, 0.1, None),
        (9.336, 1.763, (1.59282, 68.6)),
        (-8.353, 0.8, (1.83481, 42.7)),
        (4.298, 0.385, None),
        (5.089, 2.527, (1.437, 95.1)),  # 15
        (-8.547, d16, None),
        (-13.301, 0.55, (1.437, 95.1)),
        (8.595, d18, None),
        (15.689, 1.703, (1.54358, 55.7)),
        (-20.32, 0.358, None),  # 20
        (INF, 5.731, (1.618, 63.4)),
        (INF, 0.2, None),
        (INF, 0.21, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9429767B2/table-26")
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
