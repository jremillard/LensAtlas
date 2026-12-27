"""US12578557B2/example-3: zoom lens, 23 elements, 24.72 to 116.37 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d15, d27, d32, d36, d39
    1: (24.72, 2.91, 37.12, 0.9, 38.94, 22.77, 8.95, 3.41, 14.49, 0.8),
    2: (39.97, 2.91, None, 9.49, 30.35, 12.22, 6.28, 1.62, 18.45, 11.86),
    3: (116.37, 2.91, None, 38.99, 0.85, 1.5, 2.34, 4.5, 28.45, 13.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    23: (0.0, -1.56777e-06, -2.16556e-09, 6.57664e-12, -1.33254e-14, 1.71769e-17),
    28: (0.0, -5.98706e-06, 4.16976e-09, -1.36129e-11, 2.95803e-14, -2.54789e-17),
    37: (0.0, -2.64638e-06, 2.34537e-09, -3.38245e-11, 9.90165e-14, -1.71434e-16),
}  # fmt: skip


def rows(d5, d14, d15, d27, d32, d36, d39):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (304.0, 2.2, (1.84666, 23.8)),  # 1
        (92.955, 9.24, (1.497, 81.5)),
        (-371.952, 0.15, None),
        (76.828, 5.61, (1.83481, 42.7)),
        (364.502, d5, None),  # 5
        (421.524, 1.4, (1.883, 40.8)),
        (30.091, 7.99, None),
        (-159.885, 1.0, (1.497, 81.5)),
        (51.475, 0.08, None),
        (43.008, 3.06, (2.0509, 26.9)),  # 10
        (67.114, 6.21, None),
        (-38.079, 1.1, (1.497, 81.5)),
        (327.741, 4.59, (1.85478, 24.8)),
        (-81.468, d14, None),
        (INF, d15, None),  # 15: stop
        (54.786, 3.49, (1.92286, 18.9)),
        (177.454, 8.45, None),
        (30.263, 1.5, (2.00069, 25.5)),
        (22.637, 10.55, (1.497, 81.5)),
        (-147.905, 0.13, None),  # 20
        (-282.889, 1.4, (1.8081, 22.8)),
        (58.671, 1.5, None),
        (56.597, 0.05, (1.59022, 30.1)),
        (52.518, 5.69, (1.497, 81.5)),
        (-75.427, 2.44, None),  # 25
        (-47.713, 1.3, (1.8081, 22.8)),
        (159.626, d27, None),
        (84.668, 0.07, (1.59022, 30.1)),
        (106.19, 5.61, (1.497, 81.5)),
        (-99.01, 0.15, None),  # 30
        (84.097, 7.77, (1.90043, 37.4)),
        (-75.592, d32, None),
        (293.202, 3.43, (1.98612, 16.5)),
        (-121.711, 0.15, None),
        (-172.611, 1.1, (1.90043, 37.4)),  # 35
        (43.474, d36, None),
        (-30.478, 0.45, (1.59022, 30.1)),
        (-27.469, 1.6, (1.72916, 54.7)),
        (-70.075, d39, None),
        (65.669, 5.25, (1.72916, 54.7)),  # 40
        (INF, 13.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12578557B2/example-3")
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
