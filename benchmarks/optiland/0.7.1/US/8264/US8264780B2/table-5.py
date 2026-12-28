"""US8264780B2/table-5: zoom lens, 9 elements, 3.74 to 44.84 mm, f/3.1 to 7.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18, d22
    1: (3.74, 3.1, 42.4, 0.5, 10.046, 2.0, 2.425, 0.589723),
    2: (14.21, 5.0, 10.9, 10.704, 4.19, 8.395, 1.572, 0.58922),
    3: (44.84, 7.4, 3.5, 17.034, 0.526, 15.262, 2.0, 0.582559),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.47e-03, -1.167e-04, 1.338e-07, -9.258e-07),
    10: (0.0, -1.511e-03, -5.296e-05, -1.013e-05, 0.0),
    12: (-1.0, -1.005e-03, 1.015e-04, 3.102e-05, 0.0),
    13: (0.0, 6.637e-04, 8.106e-05, 3.4e-05, 0.0),
    17: (0.0, 1.173e-03, -9.534e-05, 7.747e-06, -4.776e-07),
    18: (0.0, 1.473e-03, -1.931e-04, 1.751e-05, -8.394e-07),
}  # fmt: skip


def rows(d4, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (15.901, 0.75, (1.92286, 20.9)),  # 1
        (12.867, 0.361, None),
        (14.232, 2.728, (1.59282, 68.6)),
        (-311.365, d4, None),
        (430.453, 0.55, (1.883, 40.8)),  # 5
        (4.71, 1.333, None),
        (270.476, 0.5, (1.7725, 49.6)),
        (7.306, 0.1, None),
        (5.818, 1.087, (2.00272, 19.3)),
        (13.828, d10, None),  # 10
        (INF, 0.15, None),  # 11: stop
        (4.197, 1.191, (1.497, 81.6)),
        (-7.468, 0.1, None),
        (2.985, 0.96, (1.48749, 70.4)),
        (7.07, 0.587, (1.90366, 31.3)),  # 15
        (2.391, d16, None),
        (18.0, 1.33, (1.54358, 55.7)),
        (-24.256, d18, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),  # 20
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8264780B2/table-5")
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
