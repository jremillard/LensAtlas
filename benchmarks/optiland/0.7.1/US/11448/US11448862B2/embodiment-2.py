"""US11448862B2/embodiment-2: zoom lens, 20 elements, 101.59 to 490 mm, f/4.6 to 6.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d11, d17, d19, d26, d29, d31, d36
    1: (101.59, 4.6, 12.02, 6.27, 28.49, 13.65, 14.76, 15.47, 14.92, 18.6, 21.06),
    2: (200.0, 5.09, 6.17, 63.4, 23.08, 20.89, 7.52, 8.53, 21.85, 15.86, 29.2),
    3: (490.0, 6.8, 2.53, 96.27, 1.3, 26.39, 2.02, 2.21, 28.18, 2.73, 64.12),
}


def rows(d6, d11, d17, d19, d26, d29, d31, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (119.503, 7.8, (1.497, 81.5)),  # 1
        (1543.975, 0.2, None),
        (134.804, 2.7, (1.6134, 44.3)),
        (64.251, 10.35, (1.43875, 94.7)),
        (530.638, 1.5, None),  # 5
        (INF, d6, None),
        (645.729, 1.5, (1.6968, 55.5)),
        (59.316, 4.24, None),
        (-57.506, 1.5, (1.497, 81.5)),
        (72.624, 3.0, (1.76182, 26.5)),  # 10
        (666.468, d11, None),
        (51.663, 6.55, (1.497, 81.5)),
        (-93.175, 0.2, None),
        (55.81, 5.68, (1.5927, 35.3)),
        (-76.197, 1.8, (1.95375, 32.3)),  # 15
        (94.95, 5.0, None),
        (INF, d17, None),  # 17: stop
        (-38.041, 1.1, (1.497, 81.5)),
        (-184.227, d19, None),
        (-306.417, 4.03, (1.68893, 31.1)),  # 20
        (-38.365, 0.2, None),
        (119.586, 4.87, (1.51823, 58.9)),
        (-34.325, 1.3, (2.0509, 26.9)),
        (-185.45, 0.2, None),
        (46.171, 3.45, (1.497, 81.5)),  # 25
        (INF, d26, None),
        (117.951, 2.91, (1.64769, 33.8)),
        (-80.676, 1.2, (1.7725, 49.6)),
        (38.148, d29, None),
        (56.252, 5.89, (1.48749, 70.2)),  # 30
        (-72.765, d31, None),
        (-86.407, 1.4, (1.59282, 68.6)),
        (46.956, 4.26, None),
        (-79.513, 1.4, (1.497, 81.5)),
        (52.671, 4.85, (1.72047, 34.7)),  # 35
        (-431.246, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11448862B2/embodiment-2")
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
