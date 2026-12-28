"""US8264780B2/table-1: zoom lens, 9 elements, 3.67 to 43.99 mm, f/3.1 to 7.3. Optiland 0.7.1.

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
    1: (3.67, 3.1, 42.8, 0.5, 10.046, 2.0, 2.354, 0.589),
    2: (14.21, 5.1, 10.9, 10.955, 4.242, 8.466, 1.375, 0.590492),
    3: (43.99, 7.3, 3.6, 17.063, 0.5, 14.751, 2.0, 0.582844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.221e-03, 1.181e-05, -1.633e-06, -1.16e-06),
    10: (0.0, -1.298e-03, 1.286e-04, -2.066e-05, 0.0),
    12: (-1.0, -9.3e-04, 1.325e-04, 2.237e-05, 0.0),
    13: (0.0, 6.02e-04, 1.132e-04, 2.562e-05, 0.0),
    17: (0.0, 1.076e-03, -5.826e-05, 4.196e-06, -2.137e-07),
    18: (0.0, 1.437e-03, -1.688e-04, 1.458e-05, -5.809e-07),
}  # fmt: skip


def rows(d4, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (15.396, 0.75, (1.92286, 20.9)),  # 1
        (12.536, 0.38, None),
        (13.919, 2.743, (1.59282, 68.6)),
        (-485.244, d4, None),
        (-272.42, 0.55, (1.83481, 42.7)),  # 5
        (4.632, 1.377, None),
        (94.355, 0.5, (1.755, 52.3)),
        (5.257, 0.1, None),
        (4.828, 1.389, (1.82115, 24.1)),
        (19.861, d10, None),  # 10
        (INF, 0.15, None),  # 11: stop
        (4.152, 1.188, (1.497, 81.6)),
        (-7.828, 0.1, None),
        (3.084, 0.929, (1.48749, 70.4)),
        (6.818, 0.699, (1.90366, 31.3)),  # 15
        (2.384, d16, None),
        (18.0, 1.383, (1.54358, 55.7)),
        (-20.999, d18, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),  # 20
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8264780B2/table-1")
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
