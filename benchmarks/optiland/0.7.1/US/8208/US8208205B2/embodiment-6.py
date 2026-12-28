"""US8208205B2/embodiment-6: zoom lens, 5 elements, 5.15 to 14.59 mm, f/3.33 to 5.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (5.15, 3.33, 36.99, 11.46, 7.38, 0.988332),
    2: (9.87, 4.54, 21.45, 3.73, 11.09, 0.985565),
    3: (14.59, 5.76, 14.89, 1.0, 14.8, 0.984299),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.750354, 6.80714e-04, 1.26025e-04, -1.22116e-05, 2.98472e-07),
    3: (0.0, 5.92022e-04, 3.81647e-05, -3.43511e-06, 7.51687e-08),
    5: (0.0, -1.22588e-03, -1.85994e-05, -2.79059e-05, 8.39605e-07),
    6: (0.0, -1.9874e-03, 2.02827e-05, 0.0, 0.0),
    9: (0.0, 6.66263e-03, 6.30092e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (-40.42, 1.0, (1.864, 40.6)),  # 1
        (5.205, 1.6, None),
        (17.424, 1.5, (1.902, 25.1)),
        (-52.689, d4, None),
        (3.74, 1.8, (1.59201, 67)),  # 5: stop
        (-29.796, 0.1, None),
        (16.107, 1.05, (1.744, 44.8)),
        (-36.974, 0.5, (1.7552, 27.5)),
        (5.292, d9, None),
        (INF, 1.0, (1.51633, 64.1)),  # 10
        (INF, d11, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208205B2/embodiment-6")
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
