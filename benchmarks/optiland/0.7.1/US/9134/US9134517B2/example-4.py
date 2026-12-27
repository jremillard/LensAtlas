"""US9134517B2/example-4: zoom lens, 15 elements, 12.62 to 100.93 mm, f/4.04 to 6.38. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d23
    1: (12.62, 4.04, 45.7, 0.88, 25.2, 2.63, 6.27),
    2: (35.69, 5.22, None, 16.27, 10.67, 5.77, 17.51),
    3: (100.93, 6.38, None, 31.74, 0.5, 11.91, 20.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 2.48501e-05, -1.48446e-07, 2.77348e-10),
    9: (0.039, 1.23777e-05, 3.5194e-08, -5.6221e-10),
    15: (0.0, -1.612e-05, -5.64022e-08, -5.89993e-10),
    16: (-1.018, 2.66707e-05, 1.75697e-07, 0.0),
    17: (0.0, 4.71687e-05, 0.0, 0.0),
    22: (0.0, -1.33323e-04, 0.0, 0.0),
    23: (0.0, -9.95392e-05, -6.5857e-07, 0.0),
}  # fmt: skip


def rows(d7, d15, d21, d23):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (100.0, 1.2, (2.00069, 25.46)),  # 1
        (51.208, 3.47, (1.497, 81.61)),
        (93.167, 0.29, None),
        (58.951, 3.74, (1.72916, 54.68)),
        (299.583, 0.3, None),  # 5
        (42.295, 3.41, (1.6516, 58.55)),
        (116.703, d7, None),
        (1191.958, 1.0, (1.88202, 37.22)),
        (10.778, 4.99, None),
        (-30.0, 1.0, (1.883, 40.76)),  # 10
        (-389.403, 0.3, None),
        (75.913, 3.29, (1.94595, 17.98)),
        (-33.721, 0.69, None),
        (-23.0, 1.0, (1.88202, 37.22)),
        (-46.754, d15, None),  # 15
        (12.817, 3.16, (1.58313, 59.38)),
        (-67.624, 1.0, None),
        (INF, 2.0, None),  # 18: stop
        (19.745, 1.0, (1.90366, 31.32)),
        (8.219, 3.65, (1.48749, 70.23)),  # 20
        (-28.313, d21, None),
        (3160.225, 1.0, (1.52542, 55.78)),
        (12.4, d23, None),
        (-68.064, 3.71, (1.497, 81.61)),
        (-19.501, 0.3, None),  # 25
        (-63.326, 1.0, (1.90366, 31.32)),
        (-250.27, 2.73, (1.497, 81.61)),
        (-40.0, 12.34, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9134517B2/example-4")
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
