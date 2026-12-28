"""US9897788B2/example-2: zoom lens, 11 elements, 14.4 to 14.95 mm, f/4.11 to 3.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d2, d4, d8, d10, d16, d22
    1: (14.4, 4.11, 56.35, 11.7, 13.58, 1.0, 28.11, 4.4, 38.0),
    2: (17.0, 4.12, 51.84, 11.7, 13.58, 1.0, 17.23, 5.34, 41.36),
    3: (23.3, 4.12, 42.88, 11.7, 13.58, 1.0, 0.5, 7.45, 49.74),
    4: (14.95, 3.54, 55.36, 20.7, 4.58, 2.4, 26.71, 4.4, 38.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.688974, -2.50316e-06, -7.2342e-09, 3.38423e-11, -8.47767e-14, 1.04407e-16, -5.30401e-20),
    6: (-0.426124, 6.08577e-06, -2.21942e-09, -1.22356e-10, 6.52737e-13, -1.51921e-15, 0.0),
    22: (0.0, 6.2859e-05, 2.0336e-08, 1.09045e-08, -2.43925e-10, 2.3377e-12, 0.0),
}  # fmt: skip


def rows(d2, d4, d8, d10, d16, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (54.221, 3.0, (1.883, 40.8)),  # 1
        (30.036, d2, None),
        (39.029, 3.0, (1.7725, 49.6)),
        (22.163, d4, None),
        (31.408, 2.0, (1.497, 81.5)),  # 5
        (15.811, 17.67, None),
        (-43.849, 1.5, (1.53775, 74.7)),
        (-291.121, d8, None),
        (63.361, 4.42, (1.7495, 35.3)),
        (-181.295, d10, None),  # 10
        (INF, 0.0, None),
        (19.945, 1.0, (1.85478, 24.8)),
        (15.824, 4.86, (1.57501, 41.5)),
        (-45.2, 1.63, None),
        (-30.862, 1.0, (1.62052, 58.4)),  # 15
        (66.542, d16, None),
        (INF, 3.21, None),  # 17: stop
        (15.825, 5.13, (1.497, 81.5)),
        (-32.628, 0.3, None),
        (-70.502, 0.8, (1.91082, 35.3)),  # 20
        (14.573, 3.38, (1.58313, 59.4)),
        (-89.327, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9897788B2/example-2")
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
