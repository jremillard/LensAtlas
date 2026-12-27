"""US10338361B2/example-3: zoom lens, 14 elements, 8.293 to 17.287 mm, f/2.91 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d8, d17, d20, d25
    1: (8.2926, 2.91114, 53.4394, 27.1193, 1.0, 2.0072, 16.518788),
    2: (11.4941, 3.66667, None, 13.5206, 1.3035, 2.4916, 19.838203),
    3: (17.2867, 3.99781, None, 0.962, 3.4953, 2.0, 24.713286),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.09991, 4.72872e-05, -9.32205e-07, 7.99627e-09, -3.01266e-11, 4.27081e-14),
    4: (-0.587632, 3.18731e-05, -2.19619e-06, 1.92127e-08, -7.25028e-11, -3.66905e-25),
    9: (9.55981, -8.28244e-05, 6.86734e-07, -1.19701e-08, 2.3327e-10, 1.17058e-30),
    10: (0.468714, -1.61378e-05, 3.87331e-07, -3.60392e-09, 8.92024e-11, 1.50418e-27),
    21: (1.73261, 2.05696e-05, -2.28506e-07, 4.59923e-09, -2.7725e-11, -2.77381e-24),
    22: (-0.147623, 8.00543e-05, -6.07163e-07, 6.05844e-09, -3.82506e-11, -3.53748e-26),
}  # fmt: skip


def rows(d8, d17, d20, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (42.1405, 2.0, (1.83481, 42.7)),  # 1
        (19.8714, 3.0958, None),
        (14.2426, 2.0, (1.7834, 48.4)),
        (8.5809, 12.3075, None),
        (-55.0977, 3.3996, (1.53992, 65.4)),  # 5
        (23.2721, 0.6004, None),
        (23.2721, 3.6494, (1.78134, 26.5)),
        (169.4645, d8, None),
        (-34.4761, 3.8393, (1.58575, 59.5)),
        (-16.4472, 0.3, None),  # 10
        (INF, 7.3924, None),  # 11: stop
        (-169.348, 2.737, (1.84664, 25.5)),
        (-10.2006, 0.5, (2.001, 29.1)),
        (14.785, 3.4391, (1.65672, 56.7)),
        (-22.8549, 0.3, None),  # 15
        (31.7977, 7.9906, (1.497, 81.6)),
        (-15.2426, d17, None),
        (76.7862, 3.06, (1.94595, 18)),
        (-20.5831, 0.7, (1.8457, 32.5)),
        (34.4568, d20, None),  # 20
        (29.3128, 3.6845, (1.487, 70.4)),
        (-17.8685, 1.0, None),
        (-18.848, 0.7, (1.83338, 29.4)),
        (11.4198, 3.4872, (1.57884, 62.7)),
        (-175.0902, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338361B2/example-3")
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
