"""US8593736B2/embodiment-2: zoom lens, 31 elements, 8.7 to 1044 mm, f/1.8 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d12, d19, d28
    1: (8.7, 1.8, 32.3, 2.65, 295.63, 2.82),
    2: (300.0, 1.8, 1.05, 191.71, 56.75, 52.65),
    3: (1044.0, 5.7, 0.3, 205.85, 1.94, 93.32),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1628.82, 1.2734e-06, -7.94225e-10, 5.25483e-13),
    21: (-12.1122, 1.87376e-08, 6.36712e-11, -6.52874e-15),
    27: (3671.87, 2.10552e-07, -1.16472e-10, 3.54033e-14),
}  # fmt: skip


def rows(d12, d19, d28):
    """Surfaces 1 to 59: radius, thickness, (index, Abbe number)."""
    return [
        (-963.426, 6.0, (1.834, 37.2)),  # 1
        (614.111, 6.58, None),
        (1035.332, 15.81, (1.43387, 95.1)),
        (-698.421, 0.25, None),
        (983.534, 15.52, (1.43387, 95.1)),  # 5
        (-741.068, 26.27, None),
        (358.589, 19.56, (1.43387, 95.1)),
        (-1310.234, 0.25, None),
        (291.337, 14.52, (1.43387, 95.1)),
        (1163.861, 1.2, None),  # 10
        (197.14, 13.39, (1.43875, 94.9)),
        (385.087, d12, None),
        (726.621, 2.2, (2.0033, 28.3)),
        (40.686, 9.28, None),
        (-75.312, 1.4, (1.883, 40.8)),  # 15
        (47.652, 9.21, (1.92286, 18.9)),
        (-80.805, 2.43, None),
        (-47.132, 1.6, (1.816, 46.6)),
        (-170.645, d19, None),
        (174.628, 13.78, (1.618, 63.3)),  # 20
        (-152.037, 0.2, None),
        (107.082, 15.29, (1.59522, 67.7)),
        (-264.891, 0.2, None),
        (143.56, 2.3, (1.80518, 25.4)),
        (54.214, 18.57, (1.43875, 94.9)),  # 25
        (INF, 2.64, None),
        (-2446.451, 5.23, (1.60311, 60.6)),
        (-251.277, d28, None),
        (INF, 2.34, None),  # 29: stop
        (-105.663, 1.4, (1.883, 40.8)),  # 30
        (29.817, 5.82, (1.80518, 25.4)),
        (-531.514, 3.94, None),
        (-82.076, 1.85, (1.816, 46.6)),
        (118.801, 0.15, None),
        (38.43, 4.43, (1.80809, 22.8)),  # 35
        (203.623, 2.54, None),
        (-89.475, 1.58, (1.883, 40.8)),
        (113.025, 5.0, None),
        (-51.55, 2.0, (1.801, 35)),
        (171.377, 6.41, (1.51633, 64.1)),  # 40
        (-30.64, 0.49, None),
        (-80.78, 1.91, (1.64769, 33.8)),
        (-1138.836, 3.89, (1.64, 60.1)),
        (-61.233, 2.25, None),
        (370.794, 10.15, (1.64, 60.1)),  # 45
        (129.144, 6.1, None),
        (-223.002, 3.28, (1.54072, 47.2)),
        (-66.097, 3.12, None),
        (-622.604, 3.07, (1.834, 37.2)),
        (51.166, 5.34, (1.53172, 48.8)),  # 50
        (-76.406, 0.2, None),
        (3131.104, 5.12, (1.497, 81.5)),
        (-33.362, 2.5, (1.883, 40.8)),
        (-72.482, 1.18, None),
        (70.64, 8.23, (1.51823, 58.9)),  # 55
        (-70.25, 10.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 10.31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8593736B2/embodiment-2")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
