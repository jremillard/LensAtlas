"""US11841489B2/example-4: zoom lens, 24 elements, 28.81 to 484.7 mm, f/3.6 to 7.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d30, d35, d38, d40, d42
    1: (28.81, 3.6, 35.3, 0.8, 46.22, 3.17, 1.19, 25.44, 2.23, 13.85),
    2: (94.89, 5.3, 12.84, 42.0, 22.88, 1.31, 4.12, 19.33, 5.61, 43.81),
    3: (484.7, 7.2, 2.56, 89.13, 1.5, 1.5, 1.2, 26.49, 26.05, 39.37),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.78579e-06, 1.38483e-09, -3.45739e-12, 1.70654e-14),
    34: (0.0, -2.29409e-05, -1.68589e-08, 0.0, 0.0),
    35: (0.0, 2.22442e-06, -1.75687e-08, -2.35901e-12, 0.0),
    39: (0.0, -1.54091e-06, 2.39947e-08, 0.0, 0.0),
    40: (0.0, -6.09353e-06, 3.17194e-08, -1.07433e-10, 2.14422e-13),
}  # fmt: skip


def rows(d7, d15, d30, d35, d38, d40, d42):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (220.056, 1.6, (1.883, 40.8)),  # 1
        (93.279, 8.03, (1.43875, 94.7)),
        (-1293.245, 0.15, None),
        (97.1, 5.97, (1.497, 81.5)),
        (459.954, 0.15, None),  # 5
        (117.399, 5.37, (1.497, 81.5)),
        (1179.051, d7, None),
        (287.064, 1.0, (1.883, 40.8)),
        (25.736, 7.94, None),
        (-53.742, 0.8, (1.72916, 54.7)),  # 10
        (82.289, 0.15, None),
        (47.361, 5.44, (1.85478, 24.8)),
        (-68.849, 3.86, None),
        (-25.876, 1.0, (1.59282, 68.6)),
        (-165.25, d15, None),  # 15
        (INF, 0.5, None),  # 16: stop
        (31.3, 5.94, (1.65412, 39.7)),
        (-78.341, 1.5, (1.53775, 74.7)),
        (184.715, 0.64, None),
        (40.252, 4.37, (1.48749, 70.2)),  # 20
        (-87.206, 1.3, (1.95375, 32.3)),
        (81.666, 2.63, None),
        (349.412, 1.2, (2.0509, 26.9)),
        (27.148, 5.6, (1.48749, 70.2)),
        (-69.169, 0.15, None),  # 25
        (35.657, 5.32, (1.6727, 32.1)),
        (-53.436, 2.4, None),
        (-37.138, 2.92, (1.85478, 24.8)),
        (-21.053, 1.2, (1.804, 46.6)),
        (91.373, d30, None),  # 30
        (27.579, 8.08, (1.497, 81.5)),
        (-31.348, 1.2, (2.0509, 26.9)),
        (-116.343, 0.15, None),
        (70.266, 6.46, (1.58313, 59.4)),
        (-29.189, d35, None),  # 35
        (70.017, 2.72, (1.85478, 24.8)),
        (-298.217, 1.0, (1.804, 46.5)),
        (22.447, d38, None),
        (-28.961, 1.2, (1.497, 81.5)),
        (170.942, d40, None),  # 40
        (85.814, 3.17, (1.72047, 29)),
        (-2568.107, d42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11841489B2/example-4")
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
