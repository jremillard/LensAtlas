"""US8284276B2/table-30: zoom lens, 12 elements, 4.301 to 48.267 mm, f/3.29 to 5.08. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.301, 3.29469, 42.3477, 0.3248, 15.8067, 3.7184, 3.9009, 0.883848),
    2: (13.8474, 4.30198, None, 9.1089, 4.9971, 3.6596, 8.493, 0.876125),
    3: (48.2674, 5.08146, None, 19.1293, 1.0, 12.5064, 2.6832, 0.874591),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (0.0139341, -1.64227e-03, -2.91556e-04, 1.15858e-04, -3.67861e-05, 5.42493e-06, -3.77635e-07, 9.18775e-09),
    20: (0.0, -8.69167e-04, 8.47786e-05, -9.59803e-06, 1.40175e-07, 1.12463e-08, -2.7039e-10, 0.0),
    21: (0.0, -9.30204e-04, 9.56087e-05, -1.40798e-05, 6.99942e-07, -2.23827e-08, 5.20712e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (30.544, 0.75, (1.84666, 23.8)),  # 1
        (19.974, 0.01, (1.56732, 42.8)),
        (19.974, 2.87, (1.497, 81.6)),
        (119.413, 0.15, None),
        (20.781, 2.172, (1.72916, 54.7)),  # 5
        (68.256, d6, None),
        (41.23, 0.4, (1.883, 40.8)),
        (5.16, 2.917, None),
        (-28.354, 0.4, (1.7725, 49.6)),
        (11.392, 0.286, None),  # 10
        (9.452, 1.611, (1.92286, 20.9)),
        (65.982, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.357, 1.715, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (7.965, 1.399, (1.80359, 40.8)),
        (29.726, 0.01, (1.56732, 42.8)),
        (29.726, 0.4, (1.84666, 23.8)),
        (5.064, d19, None),
        (11.624, 1.578, (1.51835, 70.3)),  # 20
        (-1903.051, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8284276B2/table-30")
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
