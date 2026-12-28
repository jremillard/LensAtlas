"""US8743469B2/embodiment-1: zoom lens, 24 elements, 8.5 to 680 mm, f/1.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d10, d15, d18, d25
    1: (8.5, 1.8, 32.91, 2.72, 188.31, 79.32, 3.38),
    2: (76.0, 1.8, 4.14, 154.55, 21.86, 82.86, 14.46),
    3: (680.0, 3.6, 0.46, 199.99, 23.0, 11.73, 39.01),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (1589.85, 7.83984e-07, -1.06e-10, -9.45365e-14),
    16: (-0.23279, -2.76169e-08, -7.84294e-12, -5.59062e-16),
    20: (1.27345, 1.6395e-07, 2.17454e-11, 7.3029e-15),
    25: (-22.9995, 1.77503e-07, -6.42303e-11, -2.46646e-14),
}  # fmt: skip


def rows(d10, d15, d18, d25):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (4510.137, 6.0, (1.834, 37.2)),  # 1
        (386.258, 2.04, None),
        (387.498, 24.63, (1.43387, 95.1)),
        (-598.066, 26.05, None),
        (347.758, 18.51, (1.43387, 95.1)),  # 5
        (-2469.463, 0.25, None),
        (264.463, 15.75, (1.43387, 95.1)),
        (1013.679, 1.2, None),
        (185.339, 15.08, (1.43875, 94.9)),
        (396.88, d10, None),  # 10
        (3405.114, 2.5, (2.0033, 28.3)),
        (39.662, 12.81, None),
        (-44.916, 2.2, (1.816, 46.6)),
        (80.897, 8.55, (1.92286, 18.9)),
        (-105.161, d15, None),  # 15
        (-93.585, 1.4, (1.834, 37.2)),
        (105.86, 5.53, (1.80809, 22.8)),
        (-316.463, d18, None),
        (252.184, 10.18, (1.64, 60.1)),
        (-228.879, 0.5, None),  # 20
        (109.775, 16.38, (1.618, 63.3)),
        (-223.204, 0.2, None),
        (76.382, 2.5, (1.80518, 25.4)),
        (43.716, 25.1, (1.43875, 94.9)),
        (-275.299, d25, None),  # 25
        (INF, 2.22, None),  # 26: stop
        (-184.939, 2.0, (1.816, 46.6)),
        (33.663, 5.96, (1.84666, 23.8)),
        (145.648, 7.43, None),
        (-40.338, 2.0, (1.883, 40.8)),  # 30
        (355.473, 10.77, (1.62041, 60.3)),
        (-39.923, 20.0, None),
        (-200.0, 8.26, (1.58913, 61.1)),
        (-52.891, 5.84, None),
        (-177.827, 2.0, (1.883, 40.8)),  # 35
        (41.22, 11.33, (1.51823, 58.9)),
        (-68.686, 2.08, None),
        (-144.0, 9.34, (1.48749, 70.2)),
        (-27.419, 2.0, (1.883, 40.8)),
        (-63.155, 5.0, None),  # 40
        (90.007, 8.98, (1.53172, 48.8)),
        (-56.952, 10.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 15.01, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8743469B2/embodiment-1")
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
