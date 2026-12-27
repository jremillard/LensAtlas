"""US8120850B2/example-4: zoom lens, 17 elements, 14.513 to 138.011 mm, f/4.05 to 6.29. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d31, d33
    1: (14.5133, 4.05105, 40.2948, 0.6599, 3.5868, 18.1884, 9.6176, 2.796228),
    2: (44.3163, 5.51642, None, 22.4056, 5.1902, 8.8136, 27.5875, 2.827752),
    3: (138.0113, 6.29179, None, 41.2644, 7.26, 2.7095, 42.0853, 2.861007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-19.6414, 2.17865e-05, -7.11149e-08, -4.34378e-10, 4.69717e-12, -1.5497e-14),
    12: (0.0, -2.79093e-05, 2.0008e-06, -2.37691e-08, 1.26736e-11, 9.26223e-13),
    13: (53.5969, -4.04231e-05, 2.44155e-06, -5.158e-08, 5.92811e-10, -2.81121e-12),
    15: (0.0, -6.06935e-06, 3.73242e-08, -3.05202e-09, -7.46214e-11, -3.43954e-13),
    16: (0.0, 2.56389e-05, -7.24066e-08, -4.48824e-10, -1.28984e-10, 6.18123e-15),
    21: (0.0, 2.54758e-05, 9.61906e-08, 7.43701e-10, -3.39306e-13, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d31, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (90.3082, 1.9319, (1.84666, 23.8)),  # 1
        (50.8766, 7.3303, (1.497, 81.6)),
        (-922.8854, 0.15, None),
        (48.3493, 4.8948, (1.717, 47.9)),
        (147.061, d5, None),  # 5
        (58.1298, 1.2, (1.90681, 21.2)),
        (11.3112, 6.281, None),
        (-19.3897, 0.8945, (1.883, 40.8)),
        (-64.1944, 0.919, None),
        (30.7225, 3.7276, (1.94595, 18)),  # 10
        (-33.3526, d11, None),
        (-18.2889, 1.2011, (1.8042, 46.5)),
        (109.1135, d13, None),
        (INF, 0.8061, None),  # 14: stop
        (23.5426, 2.4382, (1.6935, 53.2)),  # 15
        (-52.7611, 5.6073, None),
        (15.346, 3.2252, (1.713, 53.9)),
        (-197.4821, 0.8088, (2.00069, 25.5)),
        (15.2588, 1.4709, None),
        (26.9054, 3.1163, (1.59201, 67)),  # 20
        (-22.3497, 0.8714, None),
        (97.1121, 3.0502, (1.80518, 25.5)),
        (-15.8663, 0.8, (1.83481, 42.7)),
        (16.6498, 1.8713, None),
        (23.4756, 4.4463, (1.497, 81.6)),  # 25
        (-14.648, 0.8, (1.83481, 42.7)),
        (-60.2022, 1.2493, None),
        (-17.3457, 0.8, (1.72916, 54.7)),
        (-39.8611, 0.2852, None),
        (33.2504, 2.6847, (1.5168, 64.2)),  # 30
        (-73.5735, d31, None),
        (INF, 4.2, (1.5168, 64.2)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8120850B2/example-4")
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
