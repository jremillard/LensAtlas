"""US12663625B2/example-5: zoom lens, 19 elements, 24.72 to 72.71 mm, f/2.88 to 2.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d28, d30, d33
    1: (24.72, 2.88, 38.63, 0.8, 23.13, 1.33, 16.46, 13.38),
    2: (54.0, 2.89, 21.83, 19.98, 4.61, 3.15, 12.35, 30.66),
    3: (72.71, 2.91, 16.57, 32.04, 2.56, 1.28, 13.77, 36.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -5.8929e-06, 7.20737e-10, -3.2703e-11, -1.4723e-15, 2.60321e-17),
    20: (0.0, 3.85594e-06, 1.8055e-08, -2.20012e-11, -2.64873e-13, 7.24324e-16),
    27: (0.0, -3.06143e-05, 9.85581e-09, 3.30039e-10, -6.90894e-13, -9.71715e-16),
    28: (0.0, -6.70785e-06, 3.40841e-08, 1.61547e-10, 4.28046e-13, -3.68131e-15),
}  # fmt: skip


def rows(d5, d13, d28, d30, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (244.959, 2.1, (1.85478, 24.8)),  # 1
        (109.187, 5.9, (1.72916, 54.7)),
        (859.737, 0.15, None),
        (66.22, 7.47, (1.59522, 67.7)),
        (369.275, d5, None),  # 5
        (89.15, 1.3, (1.883, 40.8)),
        (19.271, 8.49, None),
        (-133.903, 1.1, (1.59522, 67.7)),
        (38.612, 3.96, (1.85478, 24.8)),
        (-222.314, 3.32, None),  # 10
        (-41.614, 5.26, (1.65412, 39.7)),
        (-15.847, 1.05, (1.76385, 48.5)),
        (-84.865, d13, None),
        (INF, 0.4, None),  # 14: stop
        (35.646, 3.2, (2.001, 29.1)),  # 15
        (105.214, 2.33, None),
        (38.313, 1.1, (1.883, 40.8)),
        (20.483, 7.35, (1.59522, 67.7)),
        (-114.739, 3.2, None),
        (-33.078, 1.05, (1.77047, 29.7)),  # 20
        (35.275, 3.89, (1.497, 81.5)),
        (-458.384, 1.76, None),
        (28.726, 6.88, (1.59522, 67.7)),
        (-89.764, 0.35, None),
        (35.115, 5.0, (1.59522, 67.7)),  # 25
        (-79.121, 0.15, None),
        (-4026.92, 1.7, (1.854, 40.4)),
        (118.939, d28, None),
        (61.496, 0.9, (1.804, 46.5)),
        (25.279, d30, None),  # 30
        (-88.401, 1.4, (1.6134, 44.3)),
        (32.848, 7.96, (2.0033, 28.3)),
        (198.042, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12663625B2/example-5")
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
