"""US8537249B2/embodiment-14: zoom lens, 14 elements, 41.2 to 169.748 mm, f/4.12 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d21, d23, d25
    1: (41.1996, 4.12035, 15.0682, 1.3078, 28.9446, 2.6426, 21.7986, 1.5374, 15.049757),
    2: (83.6431, 4.94449, None, 16.2745, 13.9779, 6.7391, 14.5219, 4.7177, 15.049331),
    3: (169.7483, 5.76811, None, 29.1281, 1.1244, 2.6, 15.6274, 7.7514, 15.046203),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.58387e-05, -1.27993e-08, -6.8372e-10, -1.84605e-11),
    12: (0.0, 4.68855e-06, 1.25389e-07, -4.23695e-09, 4.87895e-12),
    17: (0.0, -2.55071e-05, 2.36069e-07, -8.19717e-09, 7.67427e-11),
}  # fmt: skip


def rows(d5, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (51.8768, 4.1776, (1.48749, 70.4)),  # 1
        (-422.8622, 0.15, None),
        (38.0009, 1.0, (1.85026, 32.3)),
        (25.0889, 5.0, (1.497, 81.6)),
        (126.3278, d5, None),  # 5
        (-2293.6864, 0.8, (1.8061, 33.3)),
        (13.039, 2.7631, (1.94595, 18)),
        (25.8497, 1.8054, None),
        (-43.0632, 0.7, (1.8042, 46.5)),
        (84.6908, d10, None),  # 10
        (17.5443, 4.5241, (1.73077, 40.5)),
        (-347.1134, 1.5, None),
        (INF, 1.6298, None),  # 13: stop
        (46.304, 0.8, (1.90366, 31.3)),
        (11.9886, 3.3962, (1.48749, 70.4)),  # 15
        (33.9854, 1.6, None),
        (21.1904, 4.7639, (1.58913, 61.3)),
        (-20.1188, 0.7, (1.76182, 26.6)),
        (-32.3797, d19, None),
        (42.118, 0.7, (1.7725, 49.6)),  # 20
        (15.5087, d21, None),
        (-23.9548, 0.8, (1.8042, 46.5)),
        (178.3769, d23, None),
        (51.0613, 3.9075, (1.84666, 23.8)),
        (-54.6606, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537249B2/embodiment-14")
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
