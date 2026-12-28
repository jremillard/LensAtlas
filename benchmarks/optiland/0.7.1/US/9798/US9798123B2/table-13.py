"""US9798123B2/table-13: zoom lens, 16 elements, 28.71 to 102.37 mm, f/3.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (28.71, 3.6, 38.1, 3.03, 19.868, 1.5, 13.303, 44.256113),
    2: (55.02, 4.6, 20.9, 18.168, 7.608, 10.051, 6.046, 58.853609),
    3: (102.37, 5.7, 11.6, 41.829, 1.7, 15.407, 1.7, 75.73596),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.829e-06, 1.156e-08, -7.323e-11, 3.898e-13),
    24: (0.0, -8.241e-06, -2.821e-08, 5.8e-10, -4.961e-14),
    25: (0.0, 6.429e-06, -4.179e-09, 1.621e-10, 1.427e-12),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (307.486, 1.5, (1.84666, 23.8)),  # 1
        (127.344, 4.64, (1.59522, 67.7)),
        (-647.263, 0.1, None),
        (48.716, 4.48, (1.58267, 46.4)),
        (85.163, d5, None),  # 5
        (59.227, 0.31, (1.52972, 42.7)),
        (59.227, 1.1, (1.91082, 35.2)),
        (15.884, 6.81, None),
        (-50.331, 0.82, (1.741, 52.7)),
        (48.199, 0.48, None),  # 10
        (31.509, 4.34, (1.80518, 25.4)),
        (-32.818, 0.56, None),
        (-24.028, 0.8, (1.883, 40.8)),
        (-119.667, d14, None),
        (INF, 3.43, None),  # 15: stop
        (70.625, 4.83, (1.6516, 58.5)),
        (-49.323, 0.1, None),
        (26.054, 1.0, (1.80518, 25.4)),
        (15.742, 5.71, (1.497, 81.6)),
        (-152.216, d20, None),  # 20
        (-50.16, 0.8, (1.72342, 38)),
        (21.57, 2.57, (1.84666, 23.8)),
        (139.769, d23, None),
        (199.617, 5.31, (1.61881, 63.8)),
        (-28.724, 0.1, None),  # 25
        (-393.053, 1.0, (1.66998, 39.3)),
        (18.334, 7.12, (1.53775, 74.7)),
        (110.225, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798123B2/table-13")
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
