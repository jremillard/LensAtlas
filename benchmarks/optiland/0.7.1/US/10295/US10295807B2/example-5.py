"""US10295807B2/example-5: zoom lens, 15 elements, 12.729 to 733.822 mm, f/3.89 to 7.49. Optiland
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

POSITIONS = {  # focal length, F-number, d6, d11, d16
    1: (12.729, 3.89, 8.597, 202.845, 2.529),
    2: (80.383, 4.71, 108.499, 87.388, 18.084),
    3: (733.822, 7.49, 148.669, 3.534, 61.768),
}


def rows(d6, d11, d16):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (255.97127, 2.5, (1.48749, 70.24)),  # 1
        (106.34514, 16.235, (1.497, 81.54)),
        (-417.09106, 0.398, None),
        (142.63823, 13.18, (1.497, 81.54)),
        (-483.92274, 4.0, (1.801, 34.97)),  # 5
        (570.72629, d6, None),
        (-115.58671, 1.0, (2.00069, 25.46)),
        (59.59656, 3.708, None),
        (-47.5412, 4.759, (1.94595, 17.98)),
        (-19.28998, 1.02, (1.8044, 39.59)),  # 10
        (-1412.36901, d11, None),
        (77.13335, 3.026, (1.618, 63.33)),
        (-100.02536, 0.1, None),
        (49.34256, 1.0, (1.90366, 31.31)),
        (25.08987, 4.196, (1.618, 63.33)),  # 15
        (1056.49837, d16, None),
        (INF, 5.019, None),  # 17: stop
        (-55.50822, 3.319, (1.6668, 33.05)),
        (44.99991, 6.659, (1.84666, 23.78)),
        (1430.50742, 22.976, None),  # 20
        (35.84652, 1.598, (1.881, 40.14)),
        (25.83913, 2.828, (1.59522, 67.73)),
        (-67.82242, 0.827, None),
        (24.65415, 0.918, (1.618, 63.33)),
        (13.14361, 20.0, None),  # 25
        (INF, 1.5, (1.5168, 64.2)),
        (INF, 17.529, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10295807B2/example-5")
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
