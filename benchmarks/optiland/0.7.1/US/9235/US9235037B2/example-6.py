"""US9235037B2/example-6: zoom lens, 7 elements, 12.24 to 39.2 mm, f/3.6 to 5.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (12.24, 3.596, 45.95, 21.113, 1.672, 7.128),
    2: (21.899, 4.202, 25.65, 8.132, 6.263, 10.401),
    3: (39.2, 5.642, 15.0, 0.981, 13.071, 16.879),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.2661e-05, -3.8964e-08, 4.7185e-10),
    2: (0.0, -7.5506e-05, 8.1074e-08, 0.0),
    3: (0.0, 2.8136e-05, 5.889e-07, 0.0),
    4: (0.0, 1.4019e-05, 4.7514e-07, 0.0),
    5: (0.0, -6.2463e-05, 2.8943e-08, -3.4348e-09),
    6: (0.0, 7.5963e-05, -1.5625e-07, 0.0),
    10: (0.0, -2.999e-05, 1.0192e-06, 0.0),
    11: (0.0, -8e-05, 0.0, 0.0),
    12: (0.0, -3.0829e-05, -1.3812e-06, 0.0),
    13: (0.0, 6.2013e-05, 1.45e-08, 0.0),
    14: (0.0, 7.6527e-05, 4.1021e-08, 6.2359e-10),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-43.488, 0.8, (1.8208, 42.71)),  # 1
        (11.867, 3.936, None),
        (37.343, 2.186, (1.92286, 20.88)),
        (1263.052, d4, None),
        (11.23, 2.998, (1.60224, 55.05)),  # 5
        (-40.577, 1.0, None),
        (INF, 2.21, None),  # 7: stop
        (26.346, 0.4, (1.8061, 33.27)),
        (7.205, 3.368, (1.497, 81.54)),
        (-43.916, d10, None),  # 10
        (28.133, 0.5, (1.80139, 45.45)),
        (10.777, d12, None),
        (-51.856, 4.094, (1.72903, 54.04)),
        (-16.091, 14.311, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9235037B2/example-6")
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
