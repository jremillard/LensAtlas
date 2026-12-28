"""US8243370B2/example-4: zoom lens, 9 elements, 6.12 to 21 mm, f/2.06 to 5.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d17, d19
    1: (6.12, 2.06, 34.08, 17.93, 4.73, 3.4),
    2: (13.49, 3.67, 19.02, 6.04, 13.72, 3.41),
    3: (21.0, 5.06, 12.49, 2.59, 23.03, 3.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -7.92076e-05, 1.37788e-06, -8.343e-09, 6.51295e-12),
    2: (-2.23444, 6.60364e-04, -8.78286e-06, 1.77727e-07, -1.5588e-09),
    7: (-0.310882, -4.88442e-05, 1.70793e-07, -2.2434e-08, 7.27768e-10),
    8: (7217.68, -1.37404e-05, 5.61129e-07, 1.03849e-08, -3.42753e-09),
    18: (0.182166, 2.6387e-05, -2.2157e-07, -5.9253e-09, 0.0),
    19: (-141.474, 2.19192e-05, 5.56289e-07, -1.94427e-08, 0.0),
}  # fmt: skip


def rows(d4, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (13061.912, 1.5, (1.84954, 40.1)),  # 1
        (6.285, 2.57, None),
        (12.282, 1.9, (1.92286, 18.9)),
        (28.59, d4, None),
        (INF, 0.0, None),  # 5: stop
        (INF, 0.4, None),
        (7.451, 2.7, (1.76414, 49)),
        (384.175, 0.15, None),
        (7.835, 2.1, (1.6968, 55.5)),
        (-31.213, 0.5, (2.0033, 28.3)),  # 10
        (4.838, 1.09, None),
        (18.613, 1.6, (1.744, 44.8)),
        (-11.5, 0.5, (1.7725, 49.6)),
        (22.093, 0.5, None),
        (15.705, 1.25, (1.7725, 49.6)),  # 15
        (-69.049, 0.0, None),
        (INF, d17, None),
        (21.713, 2.0, (1.58313, 59.4)),
        (-124.152, d19, None),
        (INF, 1.0, (1.51633, 64.1)),  # 20
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243370B2/example-4")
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
