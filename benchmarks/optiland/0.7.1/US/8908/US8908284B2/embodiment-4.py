"""US8908284B2/embodiment-4: zoom lens, 17 elements, 16.48 to 117.7 mm, f/3.6 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d16, d22, d25, d31, d35
    1: (16.48, 3.6, 39.65, 1.2, 23.64, 4.83, 3.83, 1.8, 6.36, 12.83, 0.517075),
    2: (51.87, 5.3, 14.75, 23.53, 6.53, 5.51, 3.14, 3.7, 4.46, 31.41, 0.546869),
    3: (117.7, 5.88, 6.62, 42.9, 0.7, 6.88, 1.77, 4.96, 3.2, 41.68, 0.534746),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.03167e-05, -1.86815e-08, -3.15213e-11, 0.0),
    30: (0.0, 1.14172e-05, -5.62724e-09, 5.10164e-09, -2.89528e-11),
}  # fmt: skip


def rows(d5, d12, d14, d16, d22, d25, d31, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (83.535, 2.0, (1.90366, 31.3)),  # 1
        (47.541, 6.87, (1.497, 81.5)),
        (293.619, 0.15, None),
        (50.546, 5.91, (1.60311, 60.6)),
        (367.087, d5, None),  # 5
        (196.599, 1.2, (1.83481, 42.7)),
        (14.115, 7.0, None),
        (-41.713, 0.9, (1.804, 46.6)),
        (49.783, 0.18, None),
        (31.814, 4.08, (1.92286, 20.9)),  # 10
        (-59.109, 0.85, (1.883, 40.8)),
        (209.378, d12, None),
        (48.273, 1.52, (1.804, 46.6)),
        (-189.903, d14, None),
        (-52.507, 0.8, (1.8, 29.8)),  # 15
        (127.536, d16, None),
        (18.314, 4.0, (1.58313, 59.4)),
        (-108.197, 1.5, None),
        (INF, 1.5, None),  # 19: stop
        (20.155, 0.9, (1.84666, 23.8)),  # 20
        (11.906, 4.89, (1.48749, 70.2)),
        (-55.753, d22, None),
        (95.754, 0.7, (1.883, 40.8)),
        (12.537, 2.13, (1.80518, 25.4)),
        (26.077, d25, None),  # 25
        (20.826, 2.9, (1.57099, 50.8)),
        (-83.36, 1.42, None),
        (-18.585, 3.42, (1.68893, 31.1)),
        (-12.126, 0.73, None),
        (-10.882, 1.4, (1.85135, 40.1)),  # 30
        (-41.506, d31, None),
        (INF, 1.21, (1.51633, 64.1)),
        (INF, 1.1, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908284B2/embodiment-4")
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
