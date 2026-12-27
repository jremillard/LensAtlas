"""US9500840B2/embodiment-1: zoom lens, 12 elements, 4.886 to 17.195 mm, f/1.46 to 2.38. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d2, d8, d19, d21, d25
    1: (4.8862, 1.46326, 42.1837, 0.3, 26.2611, 2.7795, 4.419, 0.627002),
    2: (9.1227, 1.79811, None, 7.8855, 9.4187, 6.4064, 5.1894, 0.642678),
    3: (17.1948, 2.37854, None, 17.2116, 0.3234, 13.8846, 5.5372, 0.625183),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -2.6865e-05, -2.19939e-08, 1.71056e-09, -1.61048e-11, 5.21813e-14, 0.0, 0.0),
    4: (-0.143006, -7.46957e-05, -4.34096e-07, -1.13634e-08, 1.73729e-10, -2.59994e-12, 0.0, 0.0),
    9: (-0.0984634, -6.88003e-05, 1.27101e-06, -5.27801e-08, 1.03956e-09, 0.0, 0.0, 0.0),
    10: (0.0, 9.49723e-06, 9.67297e-07, -1.08421e-08, -2.16963e-10, 1.4491e-11, 0.0, 0.0),
    18: (0.0, -2.43602e-04, 6.65996e-06, -9.91789e-07, 4.96802e-08, -1.47067e-09, 4.75724e-12, 0.0),
    19: (0.0, 5.29678e-05, -5.32716e-06, 8.32304e-07, -8.4539e-08, 3.34839e-09, -5.9755e-11, 0.0),
    20: (0.0, -2.21595e-04, 1.39952e-05, -1.04586e-06, 6.11792e-08, -1.38011e-09, -1.50683e-11, 1.00919e-12),
    21: (0.0, -2.80965e-04, 9.08046e-06, -3.1043e-07, 2.64379e-08, -7.01895e-10, -1.88682e-11, 1.1006e-12),
    22: (0.0, -7.92215e-04, 6.88113e-05, -2.88618e-06, 7.75972e-08, -8.87695e-10, -2.47039e-17, -1.82676e-19),
}  # fmt: skip


def rows(d2, d8, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (113.4453, 1.9, (1.83481, 42.7)),  # 1
        (-297.1745, d2, None),
        (111.987, 1.0, (1.805, 41)),
        (8.9938, 5.6842, None),
        (-29.3648, 0.5, (1.59282, 68.6)),  # 5
        (69.2114, 0.1, None),
        (23.4562, 1.73, (2.00272, 19.3)),
        (87.7088, d8, None),
        (12.035, 2.52, (1.60602, 57.4)),
        (-125.1544, 1.7359, None),  # 10
        (9.5288, 1.88, (1.7725, 49.6)),
        (56.2842, 0.01, (1.56732, 42.8)),
        (56.2842, 0.3, (1.74077, 27.8)),
        (6.9253, 2.86, None),
        (INF, 1.7, None),  # 15: stop
        (-11.503, 0.4, (1.72825, 28.3)),
        (-35.5078, 0.1, None),
        (18.9644, 2.6223, (1.55189, 71.5)),
        (-10.3964, d19, None),
        (16.1873, 1.47, (1.684, 31.3)),  # 20
        (152.0174, d21, None),
        (-14.5416, 0.6, (1.6355, 23.9)),
        (-50.7667, 0.4, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9500840B2/embodiment-1")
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
