"""US8988783B2/example-2: zoom lens, 13 elements, 12.25 to 39.15 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23
    1: (12.25, 2.88, 44.76, 0.6563, 17.6712, 0.9257, 3.9564),
    2: (22.46, 2.88, None, 9.9959, 5.2811, 3.5932, 10.6765),
    3: (39.15, 2.88, None, 25.8169, 2.0748, 1.3369, 24.4563),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.3257e-06, 2.9586e-08, -1.3884e-10, 2.31e-13),
    7: (-0.2106, -4.2574e-06, 3.9977e-08, 6.3174e-10, 0.0),
    15: (-0.2102, -1.7046e-05, -4.0879e-08, 6.357e-11, 0.0),
    16: (-0.8706, -1.9028e-07, -1.6238e-08, -3.0427e-10, 2.5628e-12),
    20: (-0.0238, -2.9632e-05, 6.7538e-08, -1.0465e-10, 0.0),
    21: (-7.4102, 4.585e-05, 1.1735e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (402.829, 2.0, (1.92286, 20.88)),  # 1
        (130.2921, 3.535, (1.72916, 54.68)),
        (2906.2339, 0.1, None),
        (54.997, 5.798, (1.7725, 49.6)),
        (211.4953, d5, None),  # 5
        (171.3646, 1.5, (1.8061, 40.88)),
        (12.4749, 7.866, None),
        (-23.182, 1.0, (1.59282, 68.63)),
        (46.1881, 0.1, None),
        (31.2674, 7.576, (2.00069, 25.46)),  # 10
        (-80.2075, 2.691, None),
        (-17.1747, 1.0, (1.48749, 70.23)),
        (-30.5038, d13, None),
        (INF, 1.0, None),  # 14: stop
        (17.1223, 6.927, (1.497, 81.61)),  # 15
        (-55.4253, 4.917, None),
        (18.4472, 4.791, (1.497, 81.54)),
        (-25.8502, 1.0, (1.738, 32.26)),
        (16.2702, 2.404, None),
        (15.1109, 3.626, (1.58313, 59.38)),  # 20
        (-52.0293, d21, None),
        (161.0226, 1.0, (1.48749, 70.23)),
        (17.1999, d23, None),
        (INF, 3.083, (1.6398, 34.46)),
        (-32.334, 11.2026, None),  # 25
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8988783B2/example-2")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
