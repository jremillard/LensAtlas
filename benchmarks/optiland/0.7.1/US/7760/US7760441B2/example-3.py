"""US7760441B2/example-3: zoom lens, 8 elements, 6.45 to 30.99 mm, f/3.8 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (6.45, 3.8, 32.35, 0.39, 10.12, 4.14, 3.88),
    2: (9.44, 4.65, 23.01, 1.3, 7.32, 8.02, 3.59),
    3: (13.88, 4.84, 15.27, 5.5, 5.28, 8.51, 4.18),
    4: (20.73, 5.34, 10.33, 8.66, 3.72, 11.02, 3.44),
    5: (30.99, 5.71, 7.02, 11.15, 1.4, 12.66, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-15.332, -1.88932e-06, 1.7031e-07, -2.61058e-09, 2.32345e-11),
    4: (-38.248, 5.19477e-04, -7.34006e-06, 1.90845e-08, 1.82324e-10),
    5: (1.559, 7.231e-04, 7.91893e-06, 3.94183e-08, -2.48833e-10),
    10: (-2.245, 4.5766e-03, 5.9772e-05, -2.12712e-09, 1.45359e-11),
    11: (-35.219, 2.68117e-03, -4.9547e-05, -3.64104e-09, 2.57477e-11),
    13: (0.239, -5.63287e-03, 1.48575e-05, -1.10759e-09, 1.06832e-10),
    14: (-12.385, 4.09059e-04, -1.6153e-06, 3.70838e-08, 4.60643e-11),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (20.036, 0.7, (1.84666, 23.78)),  # 1
        (14.064, 3.33, (1.58313, 59.38)),
        (-45.329, d3, None),
        (-18.628, 0.7, (1.52542, 55.78)),
        (9.064, 2.18, None),  # 5
        (-11.292, 0.55, (1.741, 52.64)),
        (22.629, 1.26, (1.92286, 18.9)),
        (-103.658, d8, None),
        (INF, 0.0, None),  # 9: stop
        (3.621, 1.9, (1.58313, 59.38)),  # 10
        (-12.057, 0.39, None),
        (9.689, 0.6, (1.60687, 27.03)),
        (2.733, d13, None),
        (18.299, 2.3, (1.58313, 59.38)),
        (-21.127, d15, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.59, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7760441B2/example-3")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
