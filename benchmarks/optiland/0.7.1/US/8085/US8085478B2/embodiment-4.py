"""US8085478B2/embodiment-4: zoom lens, 7 elements, 4.44 to 19.85 mm, f/2.83 to 6.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.44, 2.83, 36.89, 14.12, 3.33, 4.22),
    2: (7.43, 3.86, 27.54, 7.23, 7.13, 4.15),
    3: (19.85, 6.1, 11.05, 0.8, 22.46, 3.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-49.113, 9.27734e-05, 2.92261e-06, -8.67939e-08, 5.40258e-10),
    2: (-2.36588, 1.34626e-03, -2.27576e-05, 9.4391e-07, -1.87509e-08),
    5: (-0.255556, -3.61259e-04, -7.9165e-06, 4.71901e-07, -3.04645e-08),
    13: (-408.129, 4.18136e-04, -3.33793e-05, 1.21214e-06, -1.8308e-08),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-20.005, 1.05, (1.83, 42)),  # 1
        (7.031, 2.02, None),
        (11.901, 1.7, (1.92286, 18.9)),
        (35.445, d4, None),
        (5.46, 1.56, (1.83, 42)),  # 5
        (2137.403, 0.2, None),
        (7.682, 1.1, (1.6968, 55.5)),
        (-41.26, 0.4, (1.80518, 25.4)),
        (3.553, 0.82, None),
        (25.89, 0.9, (1.6968, 55.5)),  # 10
        (-57.751, 0.5, None),
        (INF, d12, None),  # 12: stop
        (45.596, 1.7, (1.6935, 53.2)),
        (-15.839, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085478B2/embodiment-4")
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
