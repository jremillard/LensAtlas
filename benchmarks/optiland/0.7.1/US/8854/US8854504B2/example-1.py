"""US8854504B2/example-1: zoom lens, 9 elements, 18.54 to 53.94 mm, f/3.6 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d8, d12, d14, d18
    1: (18.54, 3.6, 36.39, 22.95, 9.24, 3.27, 13.45, 19.62),
    2: (31.42, 4.16, 23.5, 8.02, 8.4, 9.94, 6.79, 29.86),
    3: (53.94, 5.88, 14.21, 1.4, 4.24, 14.44, 2.28, 48.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.3254e-05, -6.53558e-10, -5.17941e-11, 0.0),
    14: (0.0, -7.07988e-07, -2.40702e-07, 4.17993e-09, 0.0),
    16: (0.0, 3.24846e-05, 2.27137e-07, -2.19196e-09, 1.49756e-11),
}  # fmt: skip


def rows(d6, d8, d12, d14, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (61.404, 1.3, (1.804, 46.6)),  # 1
        (15.798, 5.57, None),
        (-69.171, 1.1, (1.7725, 49.6)),
        (47.063, 0.33, None),
        (27.077, 2.8, (1.92286, 20.9)),  # 5
        (63.057, d6, None),
        (37.271, 2.6, (1.58313, 59.4)),
        (-109.442, d8, None),
        (24.139, 0.8, (1.84666, 23.8)),
        (14.164, 3.4, (1.64, 60.1)),  # 10
        (-63.859, 2.0, None),
        (INF, d12, None),  # 12: stop
        (132.978, 1.8, (1.55332, 71.7)),
        (23.572, d14, None),
        (-64.653, 1.2, (1.58306, 30.2)),  # 15
        (-73.213, 0.3, None),
        (24.508, 2.2, (1.58313, 59.4)),
        (47.729, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8854504B2/example-1")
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
