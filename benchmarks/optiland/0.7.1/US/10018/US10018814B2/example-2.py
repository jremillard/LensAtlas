"""US10018814B2/example-2: zoom lens, 21 elements, 24.7 to 82.45 mm, f/2.88 to 4.18. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d28, d35, d37
    1: (24.7, 2.88, 41.2, 1.5, 23.496, 9.027, 2.0, 1.5, 19.55),
    2: (49.5, 3.66, None, 14.377, 6.83, 8.025, 8.179, 12.451, 18.0),
    3: (82.45, 4.18, None, 30.069, 1.5, 9.027, 7.861, 22.788, 18.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 4.18792e-06, -1.42449e-08, 2.61317e-11, -5.5112e-14, 7.444e-17),
    14: (0.0, -6.9177e-06, -9.53529e-09, -3.52582e-11, 0.0, 0.0),
    15: (0.0, -8.57335e-06, -1.84259e-09, -2.99082e-12, 0.0, 0.0),
    31: (0.0, 9.53637e-07, -1.23037e-08, 6.38181e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d28, d35, d37):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (359.61837, 2.0, (1.92286, 20.9)),  # 1
        (116.11567, 5.903, (1.59319, 67.9)),
        (-500.0, 0.1, None),
        (52.83898, 5.793, (1.755, 52.3)),
        (147.40256, d5, None),  # 5
        (115.9879, 0.1, (1.56093, 36.6)),
        (104.86281, 1.25, (1.83481, 42.7)),
        (15.37855, 9.261, None),
        (-34.42374, 1.0, (1.804, 46.6)),
        (1416.3307, 0.793, None),  # 10
        (227.12896, 5.779, (1.80809, 22.7)),
        (-24.67083, 0.853, None),
        (-21.21084, 1.2, (1.88202, 37.2)),
        (-41.40267, d14, None),
        (85.72894, 2.079, (1.72903, 54)),  # 15
        (-479.69633, 1.0, None),
        (INF, 1.0, None),  # 17: stop
        (32.99718, 1.0, (1.71999, 50.3)),
        (20.35793, 5.787, (1.49782, 82.6)),
        (-240.67823, 0.1, None),  # 20
        (38.71137, 4.194, (1.48749, 70.3)),
        (-88.894, 0.1, None),
        (79.80151, 4.537, (1.95, 29.4)),
        (-31.2497, 1.0, (1.79504, 28.7)),
        (19.62299, d25, None),  # 25
        (42.91576, 5.43, (1.58313, 59.4)),
        (-21.06499, 1.0, (1.79504, 28.7)),
        (-40.55627, d28, None),
        (-146.83351, 3.433, (1.84666, 23.8)),
        (-24.26623, 1.0, (1.76801, 49.2)),  # 30
        (34.22177, 4.214, None),
        (32.96615, 10.097, (1.49782, 82.6)),
        (-22.52074, 2.026, None),
        (-21.40929, 1.35, (1.90366, 31.3)),
        (-71.06117, d35, None),  # 35
        (264.25001, 2.645, (1.755, 52.3)),
        (INF, d37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10018814B2/example-2")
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
