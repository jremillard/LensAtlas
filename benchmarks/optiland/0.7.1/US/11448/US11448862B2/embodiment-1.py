"""US11448862B2/embodiment-1: zoom lens, 16 elements, 72.27 to 193.89 mm, f/4.08 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d17, d22, d25, d29
    1: (72.27, 4.08, 16.67, 1.04, 14.15, 5.42, 9.21, 18.91, 15.94, 14.44),
    2: (135.02, 4.08, 9.1, 39.38, 7.9, 9.82, 4.8, 9.71, 21.59, 24.23),
    3: (193.89, 4.12, 6.37, 56.66, 3.56, 13.52, 1.11, 2.24, 27.98, 29.66),
}


def rows(d5, d11, d14, d17, d22, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (90.644, 5.0, (1.48749, 70.2)),  # 1
        (729.457, 0.15, None),
        (118.536, 1.72, (1.6134, 44.3)),
        (44.444, 7.63, (1.497, 81.5)),
        (701.885, d5, None),  # 5
        (INF, 1.55, None),
        (61.503, 1.45, (1.51633, 64.1)),
        (30.444, 4.9, None),
        (-46.693, 1.45, (1.54072, 47.2)),
        (42.46, 2.4, (2.00069, 25.5)),  # 10
        (129.562, d11, None),
        (INF, 0.27, None),  # 12: stop
        (30.808, 5.46, (1.497, 81.5)),
        (-114.56, d14, None),
        (-34.891, 0.76, (1.76385, 48.5)),  # 15
        (21.946, 5.06, (1.8061, 40.7)),
        (-157.249, d17, None),
        (215.866, 0.86, (2.0509, 26.9)),
        (32.638, 6.46, (1.497, 81.5)),
        (-41.283, 0.15, None),  # 20
        (40.548, 4.63, (1.83481, 42.7)),
        (-194.106, d22, None),
        (-110.386, 0.9, (1.83481, 42.7)),
        (32.543, 3.04, (1.72825, 28.5)),
        (77.918, d25, None),  # 25
        (-27.078, 1.55, (1.497, 81.5)),
        (-77.278, 0.15, None),
        (133.694, 2.87, (1.85478, 24.8)),
        (-465.663, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11448862B2/embodiment-1")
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
