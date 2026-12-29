"""US10261292B2/example-2: zoom lens, 19 elements, 71.8 to 171 mm, f/4.52 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d13, d18, d33
    1: (71.8, 4.52, 16.75, 3.5, 51.25, 47.242477),
    2: (105.0, 4.97, None, 16.52, 29.9, 55.558126),
    3: (171.0, 5.88, 7.05, 28.62, 2.92, 70.39703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.78394e-06, 3.8349e-10, 1.24228e-12, -6.16341e-16),
    6: (-1.0, 5.42957e-08, -1.08796e-09, 2.99096e-12, -2.98655e-15),
    9: (-1.0, -4.04698e-07, 6.63868e-10, -1.71365e-12, 1.67413e-15),
}  # fmt: skip


def rows(d13, d18, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (64.5, 2.36, (1.5168, 63.88)),  # 1
        (32.0, 0.19, (1.56093, 36.64)),
        (28.59, 12.39, None),
        (45.02, 6.0, (1.80518, 25.45)),
        (112.67, 5.97, None),  # 5
        (-95.82, 0.19, (1.56093, 36.64)),
        (-94.75, 1.68, (1.801, 34.92)),
        (191.76, 2.3, None),
        (64.36, 6.73, (1.62299, 58.12)),
        (-121.25, 0.1, None),  # 10
        (97.56, 1.77, (1.79504, 28.69)),
        (32.56, 7.21, (1.56883, 56)),
        (-431.72, d13, None),
        (-176.72, 1.45, (1.6968, 55.52)),
        (47.36, 4.5, (1.80809, 22.74)),  # 15
        (123.31, 1.8, None),
        (-114.5, 1.45, (1.59319, 67.9)),
        (125.8, d18, None),
        (INF, 1.5, None),  # 19: stop
        (51.24, 4.0, (1.49782, 82.57)),  # 20
        (-101.77, 0.1, None),
        (48.37, 5.0, (1.49782, 82.57)),
        (-69.0, 1.41, (1.902, 25.26)),
        (261.08, 19.91, None),
        (70.21, 4.5, (1.902, 25.26)),  # 25
        (-42.61, 1.5, (1.741, 52.76)),
        (140.69, 3.55, None),
        (-218.41, 1.5, (2.00069, 25.46)),
        (42.18, 2.67, None),
        (61.25, 4.5, (1.85026, 32.35)),  # 30
        (-89.36, 9.97, None),
        (-27.54, 1.41, (1.79504, 28.69)),
        (-52.33, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10261292B2/example-2")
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
