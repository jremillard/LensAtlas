"""US12320963B2/example-2: zoom lens, 18 elements, 12.36 to 23.3 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d15, d19, d26, d29, d33
    1: (12.36, 2.91, 57.41, 22.59, 1.81, 5.47, 1.4, 7.03, 13.43),
    2: (17.28, 2.91, None, 9.36, 1.4, 3.28, 3.02, 7.6, 18.88),
    3: (23.3, 2.91, None, 1.0, 1.4, 1.3, 5.4, 7.2, 24.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 6.49432e-05, -2.09847e-07, 3.22034e-10, -3.56124e-14, -2.65892e-16, -2.11568e-19),
    4: (-0.581434, 7.42938e-05, -8.59222e-08, -1.56177e-09, 9.19947e-12, -2.30787e-14, 1.96904e-17),
    25: (0.0, -1.13378e-05, -4.96476e-09, 3.96013e-11, 5.02938e-13, 1.73732e-15, 0.0),
    26: (0.0, -6.09923e-06, 1.18821e-08, 4.84539e-11, -6.24432e-14, 4.33687e-15, 0.0),
    30: (0.0, -6.59258e-05, 7.463e-07, -5.93573e-09, 2.94143e-11, -6.27604e-14, 0.0),
    31: (0.0, -2.90274e-05, 6.29498e-07, -3.79841e-09, 1.47494e-11, -2.52922e-14, 0.0),
}  # fmt: skip


def rows(d9, d15, d19, d26, d29, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (40.613, 1.7, (1.76385, 48.5)),  # 1
        (19.325, 5.42, None),
        (31.25, 2.3, (1.58313, 59.4)),
        (17.371, 9.0, None),
        (169.823, 1.3, (1.497, 81.5)),  # 5
        (27.182, 6.81, None),
        (-204.838, 1.2, (1.43875, 94.7)),
        (26.012, 3.14, (1.72047, 34.7)),
        (72.443, d9, None),
        (31.749, 2.47, (1.54814, 45.8)),  # 10
        (INF, 0.5, None),
        (INF, 0.5, None),  # 12: stop
        (31.532, 0.9, (1.81554, 44.4)),
        (14.99, 5.8, (1.51823, 58.9)),
        (-58.79, d15, None),  # 15
        (-47.567, 0.7, (1.72047, 34.7)),
        (45.836, 1.7, (2.00069, 25.5)),
        (176.965, 2.0, None),
        (INF, d19, None),
        (36.57, 0.9, (1.83481, 42.7)),  # 20
        (17.537, 5.37, (1.43875, 94.7)),
        (169.591, 0.2, None),
        (29.382, 8.39, (1.43875, 94.7)),
        (-39.782, 0.2, None),
        (59.282, 9.17, (1.497, 81.5)),  # 25
        (-31.136, d26, None),
        (-91.656, 1.5, (2.00069, 25.5)),
        (-57.835, 0.75, (1.72047, 34.7)),
        (43.358, d29, None),
        (-27.441, 1.6, (1.854, 40.4)),  # 30
        (-60.934, 0.2, None),
        (178.49, 5.04, (1.497, 81.5)),
        (-37.343, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12320963B2/example-2")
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
