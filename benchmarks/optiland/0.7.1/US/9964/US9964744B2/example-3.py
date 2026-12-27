"""US9964744B2/example-3: zoom lens, 9 elements, 12.24 to 48.804 mm, f/3.57 to 6.41. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d19
    1: (12.24, 3.57, 45.7, 24.2, 1.346, 7.849, 14.206106),
    2: (24.441, 4.67, None, 9.114, 5.556, 14.969, 14.206394),
    3: (48.804, 6.411, None, 0.4, 14.391, 21.905, 14.210708),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -3.9379e-04, 1.0647e-05, -1.6978e-07, 1.45e-09, -5.15e-12),
    4: (0.0, -4.5183e-04, 1.1467e-05, -1.9507e-07, 1.7598e-09, -6.6344e-12),
    8: (0.0, -4.2932e-06, 4.6954e-07, -3.4902e-09, 3.0475e-11, 0.0),
    9: (0.0, 6.1702e-05, 6.0143e-07, -1.0191e-08, 8.6614e-11, 0.0),
    16: (0.0, 1.4476e-04, -8.0102e-06, 3.2317e-07, -4.3184e-09, 0.0),
    17: (0.0, 2.0586e-04, -7.8912e-06, 2.3579e-07, -2.1593e-09, 0.0),
    18: (0.0, -6.2356e-05, 8.0243e-07, -2.9536e-09, -2.1108e-12, 0.0),
    19: (0.0, -5.2173e-05, 5.386e-07, -2.4108e-10, -1.0254e-11, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (29.848, 0.8, (1.883, 40.8)),  # 1
        (11.14, 5.015, None),
        (1984.401, 1.0, (1.62263, 58.16)),
        (16.34, 0.7, None),
        (21.277, 2.585, (1.84666, 23.78)),  # 5
        (97.119, d6, None),
        (INF, 0.0, None),
        (13.066, 2.415, (1.8208, 42.71)),
        (156.306, 1.285, None),
        (INF, 1.0, None),  # 10: stop
        (25.322, 1.055, (1.8, 29.84)),
        (7.246, 3.754, (1.497, 81.54)),
        (-21.771, 0.25, None),
        (66.44, 1.0, (1.497, 81.54)),
        (48.9, d15, None),  # 15
        (505.239, 1.0, (1.61881, 63.85)),
        (13.517, d17, None),
        (-157.716, 3.653, (1.72903, 54.04)),
        (-23.343, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9964744B2/example-3")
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
