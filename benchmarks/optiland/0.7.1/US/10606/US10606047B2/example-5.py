"""US10606047B2/example-5: zoom lens, 19 elements, 16.4 to 34 mm, f/2.8 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d8, d17, d25, d34
    1: (16.4, 2.8, 53.3, 27.207, 3.0, 11.15, 23.319),
    2: (23.5, 2.84, None, 12.364, 11.348, 6.221, 30.4),
    3: (34.0, 2.85, None, 2.0, 16.997, 1.2, 43.801),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.89628e-06, 4.72674e-09, -4.61029e-12, 5.3073e-15),
    2: (-1.0, -9.24789e-07, -4.40603e-09, 4.08078e-11, -1.12994e-13),
    3: (0.0, -2.38367e-06, -3.53563e-09, 1.63815e-11, -1.35114e-13),
    25: (0.0, -1.99178e-06, -6.94424e-09, 4.45213e-11, -8.23905e-14),
    34: (0.0, 1.62225e-05, 1.55144e-08, -2.37565e-11, 6.72404e-14),
}  # fmt: skip


def rows(d8, d17, d25, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (214.03011, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 11.176, None),
        (-149.10992, 1.788, (1.7669, 46.9)),
        (166.28713, 1.9, None),
        (-178.76254, 1.7, (1.497, 81.7)),  # 5
        (70.87126, 1.2, None),
        (54.15316, 5.068, (1.7552, 27.6)),
        (-156.77207, d8, None),
        (65.37596, 4.042, (1.57957, 53.7)),
        (-86.40087, 0.1, None),  # 10
        (32.87197, 1.4, (1.84666, 23.8)),
        (18.04495, 4.835, (1.60342, 38)),
        (43.87059, 6.261, None),
        (54.51621, 4.209, (1.62299, 58.1)),
        (-64.87306, 0.1, None),  # 15
        (-89.1899, 1.0, (1.84666, 23.8)),
        (358.37492, d17, None),
        (INF, 3.263, None),  # 18: stop
        (-36.39076, 1.0, (1.804, 46.6)),
        (437.40063, 0.1, None),  # 20
        (79.71445, 3.263, (1.84666, 23.8)),
        (-81.04803, 2.0, None),
        (-98.92231, 1.0, (1.804, 46.6)),
        (45.071, 2.162, (1.80518, 25.4)),
        (97.54115, d25, None),  # 25
        (27.56072, 9.635, (1.497, 81.7)),
        (-31.58623, 1.5, (1.902, 25.3)),
        (-39.39114, 0.1, None),
        (38.11576, 1.5, (1.90366, 31.3)),
        (37.86683, 10.551, (1.48749, 70.3)),  # 30
        (-23.33658, 1.5, (1.95, 29.4)),
        (-64.06913, 1.309, None),
        (-35.25758, 2.0, (1.80604, 40.7)),
        (-66.66667, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10606047B2/example-5")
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
