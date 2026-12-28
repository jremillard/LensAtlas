"""US9500842B2/example-2: zoom lens, 18 elements, 11.4 to 20.47 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d12, d13, d20, d28, d36
    1: (11.4, 4.1, 62.21, 24.72, 5.35, 1.0, 7.05, 38.8),
    2: (17.21, 4.1, 51.51, 8.49, 2.42, 3.93, 2.95, 47.16),
    3: (23.6, 4.1, 42.51, 0.5, 0.5, 5.85, 0.5, 57.21),
    4: (14.4, 4.1, 56.36, 13.91, 4.08, 2.27, 4.69, 43.3),
    5: (20.47, 4.1, 46.59, 3.93, 1.4, 4.94, 0.96, 52.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 7.43934e-06, -3.80475e-09, 1.6287e-11, -2.54166e-14, 2.55155e-17),
    6: (-1.06541, 1.7164e-05, -4.20554e-08, 3.51755e-11, -2.27683e-13, 1.99376e-16),
    14: (-0.656414, -1.81728e-07, -7.3792e-08, 2.05476e-09, -2.78714e-11, 1.33883e-13),
    36: (-15.7779, 1.87397e-05, 1.56074e-07, 8.22872e-10, -4.88798e-12, 4.50788e-14),
}  # fmt: skip


def rows(d12, d13, d20, d28, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (39.531, 3.1, (2.001, 29.1)),  # 1
        (26.215, 9.73, None),
        (36.904, 2.5, (1.883, 40.8)),
        (22.374, 8.25, None),
        (29.106, 2.3, (1.55332, 71.7)),  # 5
        (19.423, 6.71, None),
        (71.914, 1.62, (1.91082, 35.3)),
        (33.432, 7.99, None),
        (-56.532, 1.6, (1.497, 81.5)),
        (48.416, 2.89, None),  # 10
        (43.062, 5.43, (1.72047, 34.7)),
        (-164.562, d12, None),
        (INF, d13, None),
        (28.452, 1.2, (1.88202, 37.2)),
        (17.272, 3.08, (1.62004, 36.3)),  # 15
        (412.769, 1.1, None),
        (-32.489, 2.0, (1.92286, 18.9)),
        (-31.649, 3.34, None),
        (56.306, 1.94, (1.43875, 94.9)),
        (-110.152, d20, None),  # 20
        (INF, 2.37, None),  # 21: stop
        (-71.556, 1.25, (2.001, 29.1)),
        (239.288, 0.53, None),
        (-75.928, 1.0, (1.7725, 49.6)),
        (79.219, 1.55, (1.92286, 18.9)),  # 25
        (-199.961, 1.51, (1.72151, 29.2)),
        (-188.016, 1.0, None),
        (INF, d28, None),
        (18.213, 4.95, (1.497, 81.5)),
        (-30.733, 0.1, None),  # 30
        (416.278, 1.0, (2.0033, 28.3)),
        (22.659, 0.0, None),
        (22.659, 4.48, (1.43875, 94.9)),
        (-33.949, 0.0, None),
        (-33.949, 1.4, (1.85135, 40.1)),  # 35
        (-50.079, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9500842B2/example-2")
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
