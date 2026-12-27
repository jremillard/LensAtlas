"""US12669687B2/example-4: zoom lens, 16 elements, 28.8 to 67.9 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d16, d19, d23, d25, d28, d30
    1: (28.8, 2.88, 34.93, 0.93, 21.92, 4.14, 2.0, 3.31, 12.42, 1.0, 13.0),
    2: (49.0, 2.88, None, 17.37, 7.63, 2.68, 3.46, 3.13, 12.6, 1.0, 24.49),
    3: (67.9, 2.88, None, 29.29, 3.07, 2.05, 4.09, 2.0, 13.73, 4.55, 30.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -4.20525e-06, -3.82772e-08, 2.7721e-10, -1.84598e-12, 4.133e-15),
    14: (0.0, -7.76915e-07, -4.58293e-08, 3.25378e-10, -1.82949e-12, 3.89584e-15),
    20: (0.0, -4.04521e-06, -3.55365e-08, 3.62232e-11, -4.52586e-13, -5.35347e-16),
    21: (0.0, 9.66538e-06, -2.63857e-08, 2.80285e-11, -5.56106e-13, 1.71401e-16),
}  # fmt: skip


def rows(d2, d9, d16, d19, d23, d25, d28, d30):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (79.594, 7.59, (1.497, 81.7)),  # 1
        (-835.318, d2, None),
        (73.28, 1.6, (1.8919, 37.1)),
        (21.548, 7.37, None),
        (-369.959, 1.25, (1.60311, 60.6)),  # 5
        (21.168, 6.95, (1.90366, 31.3)),
        (289.158, 4.06, None),
        (-36.165, 1.0, (1.8515, 40.8)),
        (-91.177, d9, None),
        (INF, 0.6, None),  # 10: stop
        (44.013, 3.47, (2.001, 29.1)),
        (-750.0, 2.36, None),
        (107.718, 3.73, (1.58313, 59.4)),
        (-69.983, 2.47, None),
        (-39.067, 1.2, (1.77047, 29.7)),  # 15
        (199.294, d16, None),
        (INF, 1.2, (1.85478, 24.8)),
        (29.445, 6.2, (1.497, 81.7)),
        (-54.091, d19, None),
        (54.923, 4.13, (1.58313, 59.4)),  # 20
        (-150.167, 0.2, None),
        (75.662, 6.75, (1.59522, 67.7)),
        (-33.194, d23, None),
        (83.342, 1.1, (1.6134, 44.3)),
        (24.485, d25, None),  # 25
        (-41.988, 1.3, (1.744, 44.8)),
        (59.444, 3.71, (1.92286, 20.9)),
        (-750.0, d28, None),
        (150.0, 3.0, (2.001, 29.1)),
        (-1033.371, d30, None),  # 30
        (INF, 2.0, (1.544, 66.3)),
        (INF, 1.09, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12669687B2/example-4")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
