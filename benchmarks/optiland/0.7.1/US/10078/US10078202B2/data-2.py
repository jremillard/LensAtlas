"""US10078202B2/data-2: zoom lens, 19 elements, 72.1 to 193.98 mm, f/4.56 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d19, d26, d34
    1: (72.1, 4.56, 16.7, 2.0, 27.79, 2.28, 14.98, 6.97, 42.09),
    2: (129.54, 5.42, 9.48, 15.6, 12.43, 6.64, 10.62, 4.04, 60.38),
    3: (193.98, 5.86, 6.36, 25.18, 2.24, 10.36, 6.9, 1.18, 73.43),
}


def rows(d5, d10, d16, d19, d26, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (128.168, 3.99, (1.51633, 64.1)),  # 1
        (2079.248, 12.65, None),
        (59.086, 1.25, (1.74077, 27.8)),
        (40.709, 5.48, (1.48749, 70.2)),
        (634.488, d5, None),  # 5
        (168.826, 1.05, (1.83481, 42.7)),
        (33.994, 3.53, None),
        (-85.182, 1.05, (1.61405, 55)),
        (34.442, 4.05, (1.84666, 23.8)),
        (180.491, d10, None),  # 10
        (56.489, 3.4, (1.72, 50.2)),
        (-174.468, 0.15, None),
        (40.471, 4.71, (1.48749, 70.2)),
        (-51.917, 1.05, (1.84666, 23.8)),
        (3352.883, 1.02, None),  # 15
        (INF, d16, None),  # 16: stop
        (-55.364, 0.9, (1.72047, 34.7)),
        (18.802, 3.96, (1.84666, 23.8)),
        (74.828, d19, None),
        (-116.452, 2.47, (1.804, 46.6)),  # 20
        (-38.045, 0.15, None),
        (68.055, 5.08, (1.72916, 54.7)),
        (-22.087, 0.95, (1.90366, 31.3)),
        (-294.724, 0.15, None),
        (44.979, 2.06, (1.83481, 42.7)),  # 25
        (97.58, d26, None),
        (93.185, 0.95, (1.883, 40.8)),
        (27.071, 3.09, None),
        (-51.661, 2.08, (1.84666, 23.8)),
        (-28.511, 6.82, None),  # 30
        (-25.45, 1.05, (1.883, 40.8)),
        (-949.858, 0.67, None),
        (61.889, 4.39, (1.8, 29.8)),
        (-137.229, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10078202B2/data-2")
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
