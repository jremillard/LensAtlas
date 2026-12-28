"""US11835698B2/example-4: zoom lens, 10 elements, 28.84 to 67.9 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d6, d15, d17, d19
    1: (28.84, 2.91, 32.68, 39.54, 7.16, 1.18, 7.19, 9.97),
    2: (37.16, 2.91, 29.0, 24.18, 7.52, 1.48, 7.99, 13.25),
    3: (67.9, 2.91, 17.67, 0.87, 6.8, 1.15, 11.56, 25.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -5.66177e-05, 1.43126e-06, -1.27451e-08, 6.21456e-11, -1.22837e-13),
    19: (0.0, -4.8952e-05, 1.04997e-06, -8.6128e-09, 3.71921e-11, -6.60608e-14),
}  # fmt: skip


def rows(d4, d6, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-143.018, 1.75, (1.7725, 49.6)),  # 1
        (32.312, 2.16, None),
        (35.717, 4.55, (1.84666, 23.8)),
        (60.204, d4, None),
        (48.911, 4.77, (1.54072, 47.2)),  # 5
        (-68.431, d6, None),
        (30.129, 8.11, (1.59522, 67.7)),
        (-35.015, 1.15, (2.001, 29.1)),
        (219.719, 5.51, None),
        (INF, 4.78, None),  # 10: stop
        (-101.38, 1.15, (1.58267, 46.4)),
        (16.75, 9.31, (1.497, 81.5)),
        (-44.21, 5.92, None),
        (35.21, 4.38, (1.85026, 32.3)),
        (-59.704, d15, None),  # 15
        (-515.642, 0.75, (1.7725, 49.6)),
        (61.351, d17, None),
        (-18.97, 1.7, (1.90525, 35)),
        (-107.214, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11835698B2/example-4")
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
