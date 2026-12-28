"""US12572003B2/example-7: zoom lens, 25 elements, 11.5 to 300 mm, f/2.7 to 4.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d12, d20, d25, d28
    1: (11.5, 2.7, 25.56, 1.79, 54.14, 25.58, 8.53),
    2: (58.64, 2.7, 5.36, 55.13, 2.02, 25.44, 7.45),
    3: (300.0, 4.89, 1.05, 72.25, 11.37, 2.56, 3.87),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    13: (-1.83093, 9.28166e-06, 4.57095e-08, -1.46641e-09, 1.79202e-11, -1.15334e-13, 3.82298e-16, -5.14147e-19),
    27: (-1.6006, -2.41963e-06, 1.17337e-09, -6.94747e-12, 1.70256e-14, -1.33847e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d20, d25, d28):
    """Surfaces 1 to 48: radius, thickness, (index, Abbe number)."""
    return [
        (-199.291, 1.5, (1.741, 52.6)),  # 1
        (92.793, 0.75, None),
        (93.134, 11.35, (1.43387, 95.1)),
        (-232.794, 0.2, None),
        (175.628, 6.59, (1.43387, 95.1)),  # 5
        (-352.777, 17.06, None),
        (157.316, 6.9, (1.43387, 95.1)),
        (-320.965, 0.23, None),
        (118.129, 6.64, (1.43387, 95.1)),
        (-936.511, 0.3, None),  # 10
        (85.254, 4.81, (1.43387, 95.1)),
        (177.732, d12, None),
        (-300.301, 0.6, (1.78, 40)),
        (17.248, 7.34, None),
        (-35.541, 4.17, (1.738, 32.3)),  # 15
        (-17.07, 0.8, (1.75106, 43.1)),
        (-211.013, 0.18, None),
        (57.943, 4.98, (1.738, 32.3)),
        (-39.226, 0.6, (1.75106, 43.1)),
        (-72.989, d20, None),  # 20
        (-353.75, 0.5, (1.5941, 60.5)),
        (17.521, 3.03, (1.74951, 35.3)),
        (81.16, 2.7, None),
        (-35.674, 0.5, (1.59522, 67.7)),
        (68.5, d25, None),  # 25
        (INF, 0.5, None),  # 26: stop
        (36.914, 4.67, (1.59522, 67.7)),
        (-266.118, d28, None),
        (93.731, 3.66, (1.43875, 94.9)),
        (-61.404, 0.2, None),  # 30
        (84.302, 3.81, (1.43875, 94.9)),
        (-51.43, 1.3, (1.64, 60.1)),
        (496.25, 0.2, None),
        (48.219, 1.3, (1.64, 60.1)),
        (24.53, 33.97, None),  # 35
        (30.272, 5.01, (1.43875, 94.9)),
        (-46.24, 0.2, None),
        (40.551, 5.13, (1.43875, 94.9)),
        (-21.793, 1.0, (1.6516, 58.5)),
        (-33.506, 1.05, None),  # 40
        (-40.693, 0.6, (1.95375, 32.3)),
        (37.319, 3.29, None),
        (45.065, 2.91, (1.76182, 26.5)),
        (-59.647, 1.0, (1.883, 40.8)),
        (-672.675, 4.87, None),  # 45
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 7.39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12572003B2/example-7")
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
