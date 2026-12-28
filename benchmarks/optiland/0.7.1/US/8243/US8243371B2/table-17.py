"""US8243371B2/table-17: zoom lens, 11 elements, 3.6 to 70.2 mm, f/3.1 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (3.6, 3.1, 42.2, 0.42, 12.201, 2.5, 2.452, 0.505433),
    2: (14.1, 5.0, 11.3, 11.589, 5.435, 8.824, 4.594, 0.497475),
    3: (70.2, 6.0, 2.3, 23.597, 0.946, 13.899, 1.8, 0.498386),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.458e-03, -2.669e-05, -4.796e-06, 0.0),
    12: (0.0, -1.038e-03, -2.952e-05, -3.488e-06, 0.0),
    14: (-1.0, -1.769e-04, 1.788e-04, -2.031e-05, 0.0),
    15: (0.0, 5.39e-04, 1.995e-04, -2.571e-05, 0.0),
    19: (0.0, 5.303e-04, 1.182e-04, -4.444e-06, 0.0),
    20: (0.0, 3.796e-03, -2.177e-04, 8.724e-06, -2.191e-07),
    21: (0.0, 2.715e-03, -2.634e-04, 5.511e-06, 0.0),
    22: (0.0, 1.607e-03, -3.303e-04, 1.924e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (29.768, 0.78, (2.001, 29.1)),  # 1
        (19.749, 0.513, None),
        (24.301, 1.964, (1.435, 95)),
        (135.63, 0.1, None),
        (19.393, 2.388, (1.59282, 68.6)),  # 5
        (INF, d6, None),
        (63.645, 0.55, (1.883, 40.8)),
        (6.2, 1.77, None),
        (-17.17, 0.55, (1.7725, 49.6)),
        (6.016, 0.1, None),  # 10
        (5.372, 1.2, (2.00178, 19.3)),
        (13.471, d12, None),
        (INF, 0.6, None),  # 13: stop
        (4.015, 1.344, (1.497, 81.6)),
        (-10.324, 0.1, None),  # 15
        (3.309, 1.198, (1.48749, 70.4)),
        (6.278, 0.5, (1.90366, 31.3)),
        (2.358, d18, None),
        (25.857, 2.158, (1.54358, 55.7)),
        (-6.398, 0.05, None),  # 20
        (-14.659, 0.55, (1.6355, 23.9)),
        (-409.772, d22, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.64, None),
        (INF, 0.5, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243371B2/table-17")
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
