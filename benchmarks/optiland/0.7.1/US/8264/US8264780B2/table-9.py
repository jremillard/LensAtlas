"""US8264780B2/table-9: zoom lens, 9 elements, 4 to 38.4 mm, f/3.2 to 6. Optiland 0.7.1.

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
    1: (4.0, 3.2, 42.0, 0.5, 9.585, 2.205, 2.614, 0.592702),
    2: (14.2, 5.4, 12.5, 8.269, 3.785, 9.608, 2.997, 0.601828),
    3: (38.4, 6.0, 4.7, 17.328, 1.05, 11.936, 2.3, 0.606661),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.061e-03, -1.085e-04, 8.721e-06, -1.398e-06),
    10: (0.0, -1.595e-03, 3.691e-05, -1.425e-05, 0.0),
    12: (-1.0, -7.46e-04, -5.929e-05, 6.668e-05, 0.0),
    13: (0.0, 6.823e-04, -4.934e-05, 6.107e-05, 0.0),
    17: (0.0, 7.206e-04, 9.302e-06, -1.479e-05, 5.324e-07),
    18: (0.0, 1.046e-03, -8.29e-05, -8.479e-06, 3.582e-07),
}  # fmt: skip


def rows(d4, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (15.184, 0.75, (1.92286, 20.9)),  # 1
        (12.402, 0.418, None),
        (14.142, 2.407, (1.59282, 68.6)),
        (-256.686, d4, None),
        (INF, 0.5, (1.8042, 46.5)),  # 5
        (4.448, 1.217, None),
        (14.565, 0.5, (1.72916, 54.7)),
        (4.66, 0.1, None),
        (4.316, 1.328, (1.82115, 24.1)),
        (9.493, d10, None),  # 10
        (INF, 0.15, None),  # 11: stop
        (4.723, 1.164, (1.497, 81.6)),
        (-8.136, 0.1, None),
        (2.734, 1.041, (1.48749, 70.4)),
        (5.493, 0.5, (1.90366, 31.3)),  # 15
        (2.261, d16, None),
        (18.0, 1.561, (1.54358, 55.7)),
        (-14.509, d18, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),  # 20
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8264780B2/table-9")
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
