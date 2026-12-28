"""US11768361B2/example-3: zoom lens, 21 elements, 24.72 to 232.8 mm, f/4.12 to 6.41. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d31, d34, d37
    1: (24.72, 4.12, 37.55, 1.35, 22.27, 8.55, 3.81, 15.15, 15.78),
    2: (85.0, 5.66, 14.28, 32.74, 8.68, 3.25, 4.58, 14.65, 44.87),
    3: (232.8, 6.41, 5.31, 59.27, 2.35, 1.0, 1.55, 17.54, 57.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -3.69552e-06, -1.82063e-07, 1.0613e-09, -1.28998e-11, 3.91238e-14),
    26: (0.0, 2.6906e-05, -1.86518e-07, 9.14337e-10, -1.126e-11, 3.51294e-14),
}  # fmt: skip


def rows(d5, d13, d24, d31, d34, d37):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (131.12, 1.85, (1.90366, 31.3)),  # 1
        (68.31, 8.5, (1.497, 81.5)),
        (-753.163, 0.15, None),
        (68.747, 6.49, (1.618, 63.4)),
        (673.951, d5, None),  # 5
        (254.617, 1.28, (1.8515, 40.8)),
        (20.691, 4.73, None),
        (-57.767, 1.09, (1.8515, 40.8)),
        (47.35, 0.58, None),
        (36.202, 4.53, (1.92286, 20.9)),  # 10
        (-61.289, 0.8, None),
        (-33.271, 1.03, (1.7725, 49.6)),
        (337.961, d13, None),
        (INF, 0.35, None),  # 14: stop
        (27.127, 3.03, (1.76182, 26.5)),  # 15
        (-1171.527, 0.15, None),
        (19.79, 3.52, (1.58144, 40.8)),
        (2966.939, 0.82, (2.001, 29.1)),
        (20.527, 2.68, None),
        (35.971, 0.8, (2.00069, 25.5)),  # 20
        (18.98, 4.14, (1.72, 43.7)),
        (-63.414, 2.19, None),
        (-26.193, 0.8, (2.001, 29.1)),
        (-161.735, d24, None),
        (45.834, 2.42, (1.5311, 55.9)),  # 25
        (249.12, 0.9, None),
        (-168.391, 1.25, (1.85478, 24.8)),
        (173.745, 5.51, (1.59282, 68.6)),
        (-26.675, 0.15, None),
        (45.614, 6.21, (1.497, 81.5)),  # 30
        (-45.413, d31, None),
        (93.69, 1.83, (1.8, 29.8)),
        (332.137, 1.1, (1.64, 60.1)),
        (23.511, d34, None),
        (-52.595, 1.28, (1.83481, 42.7)),  # 35
        (55.809, 5.36, (1.84666, 23.9)),
        (-108.959, d37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11768361B2/example-3")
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
