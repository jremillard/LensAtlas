"""US11768361B2/example-4: zoom lens, 21 elements, 24.74 to 269.98 mm, f/4.5 to 7.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d30, d33, d36
    1: (24.74, 4.5, 38.67, 0.85, 22.69, 15.27, 6.77, 8.13, 13.5),
    2: (79.99, 5.6, 15.14, 33.41, 10.6, 5.24, 3.26, 13.4, 47.65),
    3: (269.98, 7.1, 4.58, 80.4, 3.0, 1.03, 1.6, 18.19, 65.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    26: (0.0, -1.08436e-05, 4.17684e-09, 1.56372e-10, -1.3702e-12, 3.08084e-15),
    27: (0.0, 1.71699e-05, -8.18445e-09, 1.2355e-10, -1.04479e-12, 2.33114e-15),
}  # fmt: skip


def rows(d5, d14, d25, d30, d33, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (159.83, 1.9, (1.95375, 32.3)),  # 1
        (94.73, 7.83, (1.497, 81.5)),
        (-269.099, 0.15, None),
        (72.354, 4.93, (1.497, 81.5)),
        (175.838, d5, None),  # 5
        (184.18, 1.25, (1.883, 40.8)),
        (22.733, 4.72, None),
        (-114.801, 1.15, (1.816, 46.6)),
        (32.066, 3.03, (1.89286, 20.4)),
        (53.73, 0.2, None),  # 10
        (36.255, 3.71, (1.85896, 22.7)),
        (-134.742, 2.72, None),
        (-35.468, 1.05, (1.883, 40.8)),
        (2278.179, d14, None),
        (INF, 0.21, None),  # 15: stop
        (57.181, 3.06, (1.83481, 42.7)),
        (-57.747, 0.15, None),
        (41.068, 4.15, (1.497, 81.5)),
        (-31.694, 1.78, (2.00069, 25.5)),
        (-106.535, 1.28, None),  # 20
        (333.024, 1.33, (2.00069, 25.5)),
        (53.972, 2.2, None),
        (-36.939, 0.8, (1.53775, 74.7)),
        (51.235, 2.66, (2.00069, 25.5)),
        (-267.988, d25, None),  # 25
        (35.662, 6.3, (1.59522, 67.7)),
        (-37.172, 0.84, None),
        (-241.941, 1.0, (2.001, 29.1)),
        (41.065, 8.38, (1.48749, 70.2)),
        (-27.647, d30, None),  # 30
        (47.747, 2.6, (1.85896, 22.7)),
        (235.002, 0.9, (1.91082, 35.3)),
        (28.115, d33, None),
        (-39.766, 1.0, (1.95375, 32.3)),
        (36.123, 5.55, (1.85896, 22.7)),  # 35
        (-73.0, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11768361B2/example-4")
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
