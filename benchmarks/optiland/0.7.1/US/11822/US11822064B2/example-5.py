"""US11822064B2/example-5: zoom lens, 16 elements, 73 to 195 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d5, d10, d17, d22, d25, d27, d29
    1: (73.0, 2.88, 16.51, 1.0, 3.53, 38.22, 6.3, 10.84, 7.73, 19.68, 13.79),
    2: (130.0, 2.88, 9.45, 35.2, 24.43, 19.02, 4.59, 7.58, 11.0, 12.26, 21.21),
    3: (195.0, 2.88, 6.33, 54.28, 36.1, 2.39, 9.56, 2.0, 16.58, 4.12, 29.35),
}


def rows(d3, d5, d10, d17, d22, d25, d27, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (92.854, 2.9, (1.85478, 24.8)),  # 1
        (76.349, 9.34, (1.43875, 94.7)),
        (2132.413, d3, None),
        (91.057, 4.86, (1.497, 81.5)),
        (669.503, d5, None),  # 5
        (-312.42, 1.5, (1.762, 40.1)),
        (60.146, 3.74, None),
        (-85.768, 1.5, (1.61772, 49.8)),
        (54.938, 3.96, (2.00069, 25.5)),
        (673.93, d10, None),  # 10
        (INF, 1.0, None),  # 11: stop
        (73.511, 4.37, (1.8515, 40.8)),
        (-169.528, 1.85, None),
        (-54.502, 1.5, (1.76182, 26.5)),
        (46.881, 0.56, None),  # 15
        (46.167, 4.86, (2.001, 29.1)),
        (-1705.381, d17, None),
        (-202.84, 3.1, (2.0033, 28.3)),
        (-57.967, 0.2, None),
        (54.407, 7.03, (1.59522, 67.7)),  # 20
        (-37.608, 1.7, (2.00069, 25.5)),
        (1034.169, d22, None),
        (263.032, 3.32, (1.92286, 20.9)),
        (-58.168, 1.3, (1.8515, 40.8)),
        (31.744, d25, None),  # 25
        (44.566, 9.23, (1.48749, 70.2)),
        (-44.338, d27, None),
        (-47.76, 1.8, (1.7432, 49.3)),
        (-500.0, d29, None),
        (INF, 0.2, (1.51633, 64.1)),  # 30
        (INF, 6.42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11822064B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
