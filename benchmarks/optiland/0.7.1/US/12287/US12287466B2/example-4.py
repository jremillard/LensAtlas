"""US12287466B2/example-4: zoom lens, 23 elements, 48.27 to 193.09 mm, f/3.33 to 3.57. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, d13, d21, d26
    1: (48.27, 3.33, 1.068, 7.574, 64.87),
    2: (193.09, 3.57, 35.796, 34.644, 3.072),
}


def rows(d13, d21, d26):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (332.7467, 2.1, (1.48749, 70.24)),  # 1
        (58.028, 1.577, None),
        (58.0348, 4.482, (1.82767, 23.62)),
        (92.2299, 7.345, None),
        (-169.0852, 2.0, (1.8515, 40.78)),  # 5
        (275.4204, 1.142, None),
        (271.2428, 6.985, (1.52654, 79.82)),
        (-103.7184, 11.536, None),
        (84.2313, 2.201, (1.84787, 23.45)),
        (53.6814, 10.046, (1.43875, 94.66)),  # 10
        (3646.8828, 0.12, None),
        (70.4834, 6.92, (1.6892, 54.79)),
        (608.3105, d13, None),
        (62.8953, 5.288, (1.53763, 47.95)),
        (-121.7422, 1.2, (1.85, 25.78)),  # 15
        (39.875, 5.602, None),
        (-75.7941, 1.2, (1.46597, 90.06)),
        (90.8951, 0.119, None),
        (61.3464, 5.293, (1.83943, 23.03)),
        (-96.3467, 1.201, (1.84142, 43.86)),  # 20
        (-327.2169, d21, None),
        (-130.0849, 1.01, (1.79192, 48.8)),
        (29.4876, 4.988, (1.89709, 29.8)),
        (459.6532, 0.283, None),
        (-5545.9403, 1.0, (1.9, 38)),  # 25
        (82.2172, d26, None),
        (INF, 2.0, None),  # 27: stop
        (61.338, 3.351, (1.80033, 47.97)),
        (-313.333, 0.121, None),
        (34.6721, 7.546, (1.43875, 94.66)),  # 30
        (-35.0221, 1.2, (1.93599, 27.52)),
        (148.0214, 7.456, None),
        (366.0557, 3.716, (1.84667, 23.79)),
        (-45.3661, 3.11, None),
        (28.0601, 4.656, (1.53786, 56.53)),  # 35
        (354.6058, 1.392, (1.95375, 32.32)),
        (22.1048, 1.027, None),
        (31.0358, 2.229, (1.72944, 28.53)),
        (61.7411, 15.731, None),
        (-22.9013, 1.199, (1.59114, 44.96)),  # 40
        (-54.0501, 5.0, None),
        (INF, 2.0, (1.51633, 64.14)),
        (INF, 27.237, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12287466B2/example-4")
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
