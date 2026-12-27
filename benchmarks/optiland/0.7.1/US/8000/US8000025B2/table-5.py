"""US8000025B2/table-5: zoom lens, 12 elements, 4.343 to 48.624 mm, f/3.32 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3435, 3.32176, 42.1252, 0.3325, 15.6779, 3.7027, 4.0398, 0.885036),
    2: (13.8635, 4.29281, None, 9.1692, 5.032, 3.3848, 8.6464, 0.878775),
    3: (48.6242, 5.09761, None, 18.9873, 1.0, 12.5529, 2.7587, 0.880962),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (0.248612, -1.72469e-03, -2.47114e-04, 8.90838e-05, -3.12229e-05, 5.32264e-06, -4.63452e-07, 1.59112e-08),
    20: (0.0, -8.09583e-04, 7.87583e-05, -9.48222e-06, 1.69233e-07, 1.30664e-08, -4.30331e-10, 0.0),
    21: (0.0, -8.68096e-04, 8.93558e-05, -1.40719e-05, 7.56809e-07, -2.21847e-08, 3.91923e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (29.967, 0.75, (1.84666, 23.8)),  # 1
        (19.761, 0.01, (1.56732, 42.8)),
        (19.761, 2.87, (1.497, 81.6)),
        (113.143, 0.15, None),
        (20.523, 2.172, (1.72916, 54.7)),  # 5
        (66.072, d6, None),
        (42.984, 0.4, (1.883, 40.8)),
        (5.24, 2.873, None),
        (-26.743, 0.4, (1.72916, 54.7)),
        (11.797, 0.414, None),  # 10
        (9.876, 1.611, (1.92286, 20.9)),
        (49.9, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.351, 1.715, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.178, 1.399, (1.80359, 40.8)),
        (26.898, 0.01, (1.56732, 42.8)),
        (26.898, 0.4, (1.84666, 23.8)),
        (5.128, d19, None),
        (11.581, 1.578, (1.51835, 70.3)),  # 20
        (-1903.051, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8000025B2/table-5")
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
