"""US8988783B2/example-1: zoom lens, 16 elements, 12.27 to 39.2 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d24
    1: (12.27, 2.88, 44.075, 0.7947, 21.1256, 1.35, 3.1082),
    2: (21.97, 2.88, None, 4.0667, 7.8959, 7.399, 9.9266),
    3: (39.2, 2.88, None, 22.3141, 1.5004, 13.2829, 10.5817),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.5542e-05, 0.0, 0.0),
    7: (0.3199, -1.3902e-05, -3.7218e-08, 0.0),
    15: (-0.356, -2.0358e-05, -8.8225e-09, -1.1013e-11),
    16: (0.0, -2.3426e-06, 0.0, 0.0),
    20: (-0.4174, -2.0888e-05, 2.0485e-08, -3.0249e-11),
    21: (3.345, 1.9632e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d24):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (182.0248, 2.4, (1.84666, 23.78)),  # 1
        (87.8417, 4.148, (1.60311, 60.64)),
        (INF, 0.15, None),
        (62.0596, 3.883, (1.72916, 54.68)),
        (226.0435, d5, None),  # 5
        (298.9904, 1.5, (1.8061, 40.88)),
        (14.4879, 7.668, None),
        (-25.2722, 1.2, (1.7725, 49.6)),
        (83.5456, 0.15, None),
        (50.7017, 3.311, (1.92286, 20.88)),  # 10
        (-47.356, 3.294, None),
        (-18.1882, 1.1, (1.48749, 70.23)),
        (-43.8608, d13, None),
        (INF, 1.5, None),  # 14: stop
        (18.6553, 4.964, (1.497, 81.54)),  # 15
        (-63.1764, 5.244, None),
        (21.7188, 4.874, (1.497, 81.54)),
        (32.4127, 1.2, (1.92286, 20.88)),
        (14.7886, 1.632, None),
        (15.1321, 4.859, (1.58313, 59.38)),  # 20
        (-44.0345, d21, None),
        (-262.2626, 2.05, (1.84666, 23.78)),
        (-33.0062, 1.0, (1.72916, 54.68)),
        (17.1689, d24, None),
        (30.4652, 5.28, (1.497, 81.54)),  # 25
        (-36.5007, 0.363, None),
        (71.3147, 3.718, (1.48749, 70.23)),
        (-130.4071, 1.5, (1.902, 25.1)),
        (228.5548, 10.0027, None),
        (INF, 4.0, (1.51633, 64.14)),  # 30
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8988783B2/example-1")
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
