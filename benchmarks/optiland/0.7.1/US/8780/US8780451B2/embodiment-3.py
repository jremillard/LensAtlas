"""US8780451B2/embodiment-3: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. Optiland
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
    1: (14.4901, 3.64044, 40.6348, 15.9237, 3.2316, 5.8888, 14.199098),
    2: (24.2339, 5.30477, None, 6.4273, 7.462, 7.3314, 14.198802),
    3: (40.5297, 5.82432, None, 0.6, 14.3893, 8.8853, 14.197767),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0, 5.99515e-07, 0.0, 0.0),
    2: (0.0, -2.4776e-05, -1.49379e-08, 9.35895e-09, 1.19674e-11),
    3: (0.0, -1.55227e-05, 4.44467e-07, 1.62023e-08, -1.66412e-10),
    4: (0.0, 0.0, 1.14114e-06, 0.0, 0.0),
    7: (0.0, -3.5589e-05, -5.87816e-07, 2.39229e-08, -2.31393e-09),
    8: (0.0, 5.59122e-05, -8.26971e-07, 1.66233e-08, -2.32755e-09),
    15: (0.0, -2.83318e-04, 2.24454e-07, -1.44655e-08, 7.84135e-10),
    16: (0.0, -2.71306e-04, -2.85318e-06, 0.0, 0.0),
    17: (0.0, 4.73183e-05, -1.183e-07, 0.0, 0.0),
    18: (0.0, -9.29919e-06, 4.89106e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (15.7821, 0.8, (1.854, 40.4)),  # 1
        (9.1253, 5.4505, None),
        (-16.5695, 0.6, (1.587, 59.6)),
        (77.9769, 0.2, None),
        (18.3659, 1.1794, (2.00272, 19.3)),  # 5
        (28.1185, d6, None),
        (11.6275, 1.8723, (1.7555, 45.6)),
        (106.4184, 1.114, None),
        (INF, 2.0, None),  # 9: stop
        (20.5909, 0.4, (1.90366, 31.3)),  # 10
        (7.4861, 2.9248, (1.497, 81.6)),
        (-28.7324, 0.5, None),
        (29.594, 1.3, (1.56732, 42.8)),
        (-122.1588, d14, None),
        (38.3784, 0.4, (1.81, 41)),  # 15
        (9.0418, d16, None),
        (63.459, 3.5847, (1.7555, 45.6)),
        (-36.1359, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8780451B2/embodiment-3")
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
