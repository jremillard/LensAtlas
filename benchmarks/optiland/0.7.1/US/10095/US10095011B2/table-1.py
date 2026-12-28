"""US10095011B2/table-1: zoom lens, 18 elements, 16.52 to 48.35 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d22, d32
    1: (16.52, 2.9, 41.8, 2.626, 17.997, 7.37, 37.297359),
    2: (28.36, 2.9, 26.7, 15.765, 7.398, 3.129, 49.961231),
    3: (48.35, 2.9, 16.3, 29.757, 1.1, 0.854, 64.367439),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.893e-05, -2.609e-08, 7.632e-11, -1.299e-13, 3.14e-16),
    27: (0.0, 2.537e-05, -2.027e-09, 5.038e-11, -5.617e-14, 0.0),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (248.342, 1.5, (1.84666, 23.8)),  # 1
        (95.44, 4.542, (1.7725, 49.6)),
        (499.141, 0.15, None),
        (54.444, 4.584, (1.7725, 49.6)),
        (123.687, d5, None),  # 5
        (96.321, 0.2, (1.52972, 42.7)),
        (55.321, 1.2, (1.883, 40.8)),
        (15.77, 9.661, None),
        (-45.755, 1.0, (1.883, 40.8)),
        (61.022, 0.658, None),  # 10
        (47.797, 4.447, (1.65412, 39.7)),
        (-34.77, 1.914, None),
        (-18.669, 0.9, (1.72916, 54.7)),
        (62.955, 3.285, (1.84666, 23.8)),
        (-50.625, d15, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (48.041, 4.569, (1.804, 46.6)),
        (-61.324, 0.2, None),
        (41.565, 3.351, (1.497, 81.6)),
        (358.984, 2.34, None),  # 20
        (-41.141, 1.2, (1.883, 40.8)),
        (114.231, d22, None),
        (36.124, 5.12, (1.497, 81.6)),
        (-44.979, 2.737, None),
        (9318.559, 2.179, (1.84666, 23.8)),  # 25
        (85.561, 0.5, (1.52972, 42.7)),
        (-694.915, 1.882, None),
        (-61.581, 0.9, (1.90366, 31.3)),
        (40.782, 5.9, (1.497, 81.6)),
        (-41.987, 1.0, None),  # 30
        (1027.636, 4.906, (1.744, 44.8)),
        (-36.676, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095011B2/table-1")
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
