"""US8611019B2/embodiment-3: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4901, 3.64064, 40.6327, 15.9226, 3.2285, 5.8973, 14.19931),
    2: (24.234, 5.30504, None, 6.4243, 7.462, 7.3296, 14.199242),
    3: (40.5304, 5.82484, None, 0.6, 14.3877, 8.8907, 14.199068),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0, 7.0847e-07, 0.0, 0.0),
    2: (0.0, -2.48204e-05, 1.06655e-07, 1.00477e-08, 5.5607e-11),
    3: (0.0, -1.76159e-05, 3.45796e-07, 2.23873e-08, -2.37117e-10),
    4: (0.0, 0.0, 1.20476e-06, 0.0, 0.0),
    7: (0.0, -3.50363e-05, -5.66078e-07, 2.33699e-08, -2.28748e-09),
    8: (0.0, 5.69539e-05, -8.34725e-07, 1.73616e-08, -2.32162e-09),
    15: (0.0, -2.83984e-04, 1.62802e-07, -1.03191e-08, 7.16312e-10),
    16: (0.0, -2.72867e-04, -2.84701e-06, 0.0, 0.0),
    17: (0.0, 4.75592e-05, -1.19058e-07, 0.0, 0.0),
    18: (0.0, -9.33812e-06, 4.8566e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (16.0492, 0.8, (1.854, 40.4)),  # 1
        (9.2353, 5.4538, None),
        (-16.403, 0.6, (1.587, 59.6)),
        (80.201, 0.2, None),
        (18.4228, 1.1756, (2.00272, 19.3)),  # 5
        (28.2608, d6, None),
        (11.6316, 1.8732, (1.7555, 45.6)),
        (106.4204, 1.1146, None),
        (INF, 2.0, None),  # 9: stop
        (20.6144, 0.4, (1.90366, 31.3)),  # 10
        (7.4922, 2.9248, (1.497, 81.6)),
        (-28.6148, 0.5, None),
        (29.5506, 1.3, (1.56732, 42.8)),
        (-124.1931, d14, None),
        (37.9797, 0.4, (1.81, 41)),  # 15
        (9.0285, d16, None),
        (64.3057, 3.5793, (1.7555, 45.6)),
        (-35.9647, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8611019B2/embodiment-3")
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
