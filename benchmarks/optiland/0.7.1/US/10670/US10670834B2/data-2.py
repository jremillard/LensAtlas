"""US10670834B2/data-2: zoom lens, 21 elements, 24.7 to 67.9 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d22, d41
    1: (24.7, 2.91, 41.21, 0.9, 4.32, 14.26, 7.84, 16.31),
    2: (44.35, 2.91, 26.0, 16.97, 5.96, 5.39, 3.15, 31.98),
    3: (67.9, 2.91, 17.67, 28.31, 6.21, 1.17, 1.54, 46.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.74742e-06, -1.55928e-09, 2.03209e-12, -4.46823e-15, 4.09239e-18),
    14: (0.0, -4.00221e-05, 2.69271e-07, -1.39051e-09, 3.86824e-12, -3.07238e-15),
    15: (0.0, -3.72813e-05, 2.66837e-07, -1.41507e-09, 4.29655e-12, -5.029e-15),
    28: (0.0, -1.9549e-05, -1.97181e-08, -5.56893e-11, 5.6381e-13, -1.30707e-15),
    39: (0.0, -4.60311e-06, -8.06725e-09, -1.36554e-11, 4.84124e-14, -2.11891e-16),
}  # fmt: skip


def rows(d5, d13, d15, d22, d41):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (266.943, 2.0, (1.8081, 22.8)),  # 1
        (107.248, 5.2, (1.72916, 54.7)),
        (582.229, 0.15, None),
        (70.988, 5.77, (1.72916, 54.7)),
        (235.023, d5, None),  # 5
        (83.175, 1.7, (1.854, 40.4)),
        (19.439, 9.8, None),
        (-64.009, 1.35, (1.59522, 67.7)),
        (25.043, 0.0, None),
        (25.043, 7.0, (1.8081, 22.8)),  # 10
        (571.374, 2.1, None),
        (-43.459, 2.24, (1.64769, 33.8)),
        (-40.066, d13, None),
        (-42.596, 1.4, (1.7725, 49.6)),
        (-283.991, d15, None),  # 15
        (72.447, 4.13, (1.72916, 54.7)),
        (-113.883, 2.5, None),
        (INF, 0.3, None),  # 18: stop
        (40.067, 6.13, (1.6968, 55.5)),
        (-144.33, 2.09, None),  # 20
        (-46.413, 1.35, (2.001, 29.1)),
        (274.541, d22, None),
        (INF, -0.35, None),
        (55.123, 7.28, (1.59522, 67.7)),
        (-60.553, 0.15, None),  # 25
        (24.634, 8.33, (1.497, 81.5)),
        (-112.588, 0.15, None),
        (47.182, 1.3, (1.854, 40.4)),
        (15.1, 3.96, (1.497, 81.5)),
        (26.904, 2.61, None),  # 30
        (49.476, 1.55, (1.95906, 17.5)),
        (93.452, 0.9, (1.95375, 32.3)),
        (32.229, 3.3, None),
        (-62.042, 1.1, (2.001, 29.1)),
        (-100.985, 2.93, None),  # 35
        (207.275, 3.89, (1.48749, 70.2)),
        (-55.93, 2.61, None),
        (-26.377, 1.73, (1.58313, 59.4)),
        (-63.015, 0.15, None),
        (-822.23, 3.48, (2.00069, 25.5)),  # 40
        (-67.577, d41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10670834B2/data-2")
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
