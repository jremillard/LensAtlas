"""US11435563B2/example-7: zoom lens, 19 elements, 24.72 to 67.89 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d3, d12, d22, d35
    1: (24.72, 2.91, 41.19, 3.86, 21.08, 6.42, 11.03),
    2: (44.01, 2.91, 26.18, 27.58, 8.53, 2.97, 22.11),
    3: (67.89, 2.91, 17.68, 43.23, 1.8, 1.63, 33.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -4.89176e-06, -1.89448e-08, 1.42066e-10, -8.42108e-13, 1.77119e-15),
    19: (0.0, 1.50785e-06, -1.41761e-09, 1.89887e-11, -1.18817e-13, 2.50179e-16),
    29: (0.0, 5.25648e-06, -5.61156e-08, 1.99826e-10, -2.39535e-12, 4.13183e-15),
    32: (0.0, -5.62391e-05, 1.35545e-07, -1.56451e-09, 2.30257e-12, -1.16786e-14),
    33: (0.0, -3.23321e-05, 2.46379e-07, -1.19054e-09, 4.12685e-12, -5.89605e-15),
}  # fmt: skip


def rows(d3, d12, d22, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (67.006, 2.1, (1.95906, 17.5)),  # 1
        (60.331, 9.01, (1.59522, 67.7)),
        (198.54, d3, None),
        (59.07, 1.35, (1.883, 40.8)),
        (18.104, 9.02, None),  # 5
        (-216.041, 1.3, (1.53775, 74.7)),
        (25.192, 4.55, (1.85478, 24.8)),
        (60.145, 2.45, None),
        (-86.799, 3.31, (1.77057, 44.1)),
        (-33.649, 0.97, None),  # 10
        (-26.699, 1.35, (1.76802, 49.2)),
        (-62.122, d12, None),
        (INF, 0.4, None),  # 13: stop
        (57.862, 3.64, (1.883, 40.8)),
        (-153.541, 0.15, None),  # 15
        (42.763, 7.57, (1.497, 81.5)),
        (-36.569, 1.4, (1.95375, 32.3)),
        (-1769.678, 2.16, None),
        (-123.208, 1.9, (1.76802, 49.2)),
        (45.45, 0.0, None),  # 20
        (45.45, 2.69, (1.83481, 42.7)),
        (139.787, d22, None),
        (29.547, 6.92, (1.497, 81.5)),
        (-85.458, 0.35, None),
        (59.72, 4.44, (1.59522, 67.7)),  # 25
        (-59.673, 0.15, None),
        (-173.304, 7.74, (1.53775, 74.7)),
        (-18.458, 1.45, (1.854, 40.4)),
        (405.638, 0.15, None),
        (21.79, 3.35, (1.71219, 60.6)),  # 30
        (23.273, 11.55, None),
        (-18.346, 1.7, (1.65793, 49.8)),
        (-73.971, 0.15, None),
        (-500.0, 5.02, (2.0509, 26.9)),
        (-46.069, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11435563B2/example-7")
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
