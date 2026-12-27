"""US10295807B2/example-4: zoom lens, 15 elements, 12.742 to 734.584 mm, f/3.9 to 7.44. Optiland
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

POSITIONS = {  # focal length, F-number, d7, d12, d17
    1: (12.742, 3.9, 15.029, 199.163, 2.74),
    2: (80.467, 3.89, 105.616, 89.699, 21.617),
    3: (734.584, 7.44, 140.929, 3.112, 72.891),
}


def rows(d7, d12, d17):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (217.13137, 2.504, (1.48749, 70.24)),  # 1
        (109.11879, 16.601, (1.497, 81.54)),
        (-334.71666, 1.145, None),
        (121.49144, 12.13, (1.497, 81.54)),
        (INF, 1.394, None),  # 5
        (-1084.38808, 4.0, (1.801, 34.97)),
        (314.34496, d7, None),
        (2458.85221, 1.0, (2.00069, 25.46)),
        (41.40489, 4.54, None),
        (-50.01329, 7.0, (1.95906, 17.47)),  # 10
        (-19.94426, 1.02, (1.91082, 35.25)),
        (-377.31537, d12, None),
        (82.68537, 3.339, (1.618, 63.33)),
        (-116.39447, 0.1, None),
        (53.5406, 1.163, (1.90366, 31.31)),  # 15
        (27.63487, 5.02, (1.618, 63.33)),
        (772.82848, d17, None),
        (INF, 7.492, None),  # 18: stop
        (-76.2206, 1.0, (1.89781, 38.22)),
        (121.26208, 1.829, (1.62155, 61.3)),  # 20
        (-521.93034, 6.406, None),
        (20.97422, 3.698, (1.67616, 33.12)),
        (33.20618, 17.397, None),
        (54.26052, 0.934, (1.89226, 38.77)),
        (11.17162, 3.896, (1.5806, 39.94)),  # 25
        (-82.11234, 20.0, None),
        (INF, 1.5, (1.5168, 64.2)),
        (INF, 10.288, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10295807B2/example-4")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
