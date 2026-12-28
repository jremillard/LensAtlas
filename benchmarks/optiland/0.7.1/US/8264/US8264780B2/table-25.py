"""US8264780B2/table-25: zoom lens, 9 elements, 4 to 38.4 mm, f/3.4 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18, d22
    1: (4.0, 3.4, 41.3, 0.4, 10.135, 3.636, 2.0, 0.590351),
    2: (14.2, 4.9, 11.8, 10.99, 3.728, 6.707, 4.25, 0.591251),
    3: (38.4, 6.0, 4.4, 18.852, 1.2, 11.619, 2.5, 0.597166),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -9.612e-04, -1.088e-04, 9.351e-06, -1.11e-06),
    10: (0.0, 9.882e-06, 3.788e-05, -8.101e-06, 0.0),
    12: (-1.0, -6.722e-04, 1.249e-04, -3.846e-05, 0.0),
    13: (0.0, 8.586e-04, 6.848e-05, -3.273e-05, 0.0),
    17: (0.0, -8.137e-04, -1.13e-04, -2.904e-05, 1.654e-06),
    18: (0.0, -8.264e-04, -1.718e-04, -1.885e-05, 1.181e-06),
}  # fmt: skip


def rows(d4, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (17.048, 0.75, (1.92286, 20.9)),  # 1
        (13.734, 0.453, None),
        (15.892, 2.731, (1.59282, 68.6)),
        (-122.857, d4, None),
        (37.756, 0.6, (1.883, 40.8)),  # 5
        (5.003, 1.677, None),
        (-24.273, 0.5, (1.72916, 54.7)),
        (5.384, 0.1, None),
        (4.424, 1.338, (1.82115, 24.1)),
        (15.405, d10, None),  # 10
        (INF, 0.6, None),  # 11: stop
        (4.028, 1.25, (1.497, 81.6)),
        (-7.71, 0.1, None),
        (3.409, 1.0, (1.48749, 70.4)),
        (7.666, 0.58, (1.90366, 31.3)),  # 15
        (2.545, d16, None),
        (18.0, 1.2, (1.54358, 55.7)),
        (-31.576, d18, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),  # 20
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8264780B2/table-25")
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
