"""US7817347B2/example-1: zoom lens, 9 elements, 5.11 to 47.81 mm, f/3.54 to 6. Optiland 0.7.1.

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
    1: (5.11, 3.54, 41.04, 0.3, 12.41, 4.28, 6.16),
    2: (14.96, 5.23, None, 8.11, 5.4, 13.5, 6.44),
    3: (47.81, 6.0, None, 18.43, 1.14, 17.72, 3.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.04323e-05, -3.00803e-08, 0.0, 0.0),
    4: (0.0, 1.1805e-03, -4.90687e-05, 9.80445e-07, -8.25305e-09),
    5: (0.0, 1.21707e-03, 3.60823e-05, -2.55122e-06, -1.82263e-08),
    8: (0.0, -4.99108e-04, -1.60668e-05, 4.60705e-07, -4.90352e-09),
    10: (0.0, -1.33737e-03, -2.81594e-05, -3.78589e-06, -7.30724e-08),
    11: (0.0, 9.13071e-04, -6.3811e-05, 2.56974e-06, -2.74414e-08),
    13: (0.0, -2.41554e-05, 8.05573e-05, 0.0, 0.0),
    16: (-0.082, 3.20633e-05, 3.75035e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (18.671, 0.8, (1.94595, 17.98)),  # 1
        (16.177, 3.85, (1.497, 81.54)),
        (-66.153, d3, None),
        (-24.07, 0.8, (1.85135, 40.1)),
        (5.779, 2.57, None),  # 5
        (59.959, 1.6, (2.0017, 20.64)),
        (-12.272, 0.6, (1.7725, 49.6)),
        (54.857, d8, None),
        (INF, 0.3, None),  # 9: stop
        (4.18, 2.35, (1.497, 81.54)),  # 10
        (-14.626, 0.1, None),
        (5.823, 0.7, (2.0017, 20.64)),
        (3.62, d13, None),
        (62.555, 1.6, (1.76802, 49.24)),
        (-20.469, d15, None),  # 15
        (-46.81, 0.4, (1.52542, 55.78)),
        (-75.059, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7817347B2/example-1")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
