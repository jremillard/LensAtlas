"""US8064144B2/table-24: zoom lens, 12 elements, 4.73 to 105.202 mm, f/2.94 to 5.23. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.73, 2.93911, 39.1735, 0.6545, 28.6039, 6.5672, 5.6364, 0.37011),
    2: (32.3327, 3.38403, None, 25.5975, 3.0484, 6.0613, 12.0401, 0.370018),
    3: (105.2017, 5.23447, None, 32.6534, 1.3091, 26.5797, 0.6665, 0.368987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-6.51516, 1.83172e-04, -2.80928e-06, 3.42057e-08, 9.87349e-10, -3.74201e-11),
    9: (19.6222, 1.46869e-04, -5.98441e-06, 1.36308e-07, -3.03194e-09, -4.21254e-12),
    16: (0.0, -3.48709e-04, -1.57547e-06, -9.11687e-07, 4.51561e-08, 0.0),
    19: (0.0, -7.49537e-06, 1.22932e-06, -1.00174e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (45.32568, 1.3, (1.84666, 23.8)),  # 1
        (31.96732, 6.0, (1.497, 81.6)),
        (-465.9576, 0.15, None),
        (31.02235, 3.2, (1.60311, 60.7)),
        (70.6161, d5, None),  # 5
        (101.5309, 0.7, (1.90366, 31.3)),
        (7.8689, 4.7, None),
        (-20.55497, 0.8, (1.66547, 55.2)),
        (31.47034, 0.85, None),
        (20.42499, 2.45, (1.92286, 20.9)),  # 10
        (-33.42648, 0.6, (1.83481, 42.7)),
        (140.4163, d12, None),
        (INF, 2.3, None),  # 13: stop
        (8.34831, 1.9, (1.6968, 55.5)),
        (53.23219, 2.25, None),  # 15
        (10.0129, 1.58, (1.66547, 55.2)),
        (-22.10466, 0.5, (1.71736, 29.5)),
        (6.46268, d18, None),
        (13.27992, 3.8, (1.60602, 57.4)),
        (-10.79685, 0.6, (1.68893, 31.2)),  # 20
        (-52.08229, d21, None),
        (INF, 1.5, (1.51633, 64)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8064144B2/table-24")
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
