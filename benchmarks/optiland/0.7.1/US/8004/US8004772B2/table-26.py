"""US8004772B2/table-26: zoom lens, 8 elements, 6.002 to 28.373 mm, f/3.44 to 6.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (6.0022, 3.4437, 34.9812, 14.2069, 2.936, 4.2102, 0.461277),
    2: (13.0594, 5.55842, None, 4.6883, 10.1917, 3.6751, 0.405634),
    3: (28.3731, 6.33102, None, 0.2, 24.3632, 2.9905, 0.371709),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.76012e-05, 8.73773e-07, 0.0, 0.0, 0.0, 0.0),
    2: (-1.43352, 6.73429e-04, -1.70436e-07, 1.25757e-07, 3.13106e-08, -1.68591e-09, 3.01568e-11),
    5: (0.0, -4.98245e-04, 4.02131e-06, -1.18557e-05, 2.68271e-06, -2.79815e-07, 1.08519e-08),
    15: (0.0, -3.33092e-05, 2.24255e-05, -2.42474e-06, 1.37066e-07, -2.99454e-09, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (76.42751, 1.0, (1.8047, 41)),  # 1
        (6.64817, 1.48, None),
        (7.75447, 1.6, (1.92286, 20.9)),
        (10.50123, d4, None),
        (5.5357, 1.5, (1.80434, 40.8)),  # 5
        (-674.5214, 0.3, None),
        (10.79499, 1.1, (1.72916, 54.7)),
        (-15.59648, 0.01, (1.56732, 42.8)),
        (-15.59648, 0.4, (1.76182, 26.6)),
        (4.0, 0.64, None),  # 10
        (40.99489, 1.1, (1.80146, 40.2)),
        (-40.99489, 0.3, None),
        (INF, d13, None),  # 13: stop
        (-53.29376, 1.33, (1.68863, 52.8)),
        (-12.58029, d15, None),  # 15
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-26")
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
