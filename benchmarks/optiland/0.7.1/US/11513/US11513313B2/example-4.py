"""US11513313B2/example-4: zoom lens, 18 elements, 29.5 to 62.01 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d32
    1: (29.5, 2.05, 36.26, 3.3, 19.97, 27.86),
    2: (55.96, 2.05, 21.14, 15.88, 3.33, 44.59),
    3: (62.01, 2.05, 19.23, 19.84, 2.06, 45.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 4.40847e-06, -6.65502e-09, 2.33218e-11, -4.27753e-14, 3.97452e-17),
    13: (0.0, -1.8955e-06, -1.66337e-09, -5.39284e-12, 9.54074e-15, 2.00846e-18),
    18: (0.0, 3.02728e-06, -3.04809e-09, 1.61555e-12, -6.28747e-15, 8.01506e-18),
    28: (0.0, -5.48184e-05, 1.47546e-07, -1.54308e-10, 5.34243e-15, 3.31189e-17),
    29: (0.0, -4.52422e-05, 1.72898e-07, -2.36785e-10, 1.82207e-13, -7.90015e-17),
}  # fmt: skip


def rows(d5, d13, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (150.854, 2.1, (1.8081, 22.8)),  # 1
        (67.631, 9.2, (1.72916, 54.7)),
        (234.942, 0.15, None),
        (55.67, 8.42, (1.7725, 49.6)),
        (166.444, d5, None),  # 5
        (141.978, 1.5, (1.85135, 40.1)),
        (21.106, 9.92, None),
        (-47.855, 0.9, (1.76385, 48.5)),
        (26.216, 8.34, (1.85478, 24.8)),
        (-52.51, 2.34, None),  # 10
        (-31.512, 5.59, (1.51742, 52.4)),
        (-18.748, 1.2, (1.883, 40.8)),
        (-42.199, d13, None),
        (INF, 0.3, None),  # 14: stop
        (57.61, 4.12, (1.72916, 54.7)),  # 15
        (181.689, 0.15, None),
        (39.841, 9.76, (1.804, 46.6)),
        (-112.072, 3.63, None),
        (-76.051, 1.5, (1.738, 32.3)),
        (22.014, 8.48, (1.497, 81.5)),  # 20
        (77.733, 9.98, None),
        (41.069, 7.32, (1.43875, 94.7)),
        (-155.403, 0.15, None),
        (32.33, 7.09, (1.59522, 67.7)),
        (-190.252, 0.3, None),  # 25
        (78.705, 1.1, (1.69895, 30.1)),
        (29.27, 6.2, None),
        (INF, 2.0, (1.854, 40.4)),
        (72.196, 0.5, None),
        (49.371, 1.2, (1.48749, 70.2)),  # 30
        (34.914, 5.66, (1.85025, 30.1)),
        (105.61, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11513313B2/example-4")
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
