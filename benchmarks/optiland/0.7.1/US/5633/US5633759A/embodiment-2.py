"""US5633759A/embodiment-2: zoom lens, 14 elements, 102.5 to 390.1 mm, f/4.6 to 6.62. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d5, d9, s9, d20, d25
    1: (102.5, 4.6, 3.863, 56.87, 54.57, 25.573, 37.7499),
    2: (200, 6.3, 42.578, 28.353, 26.053, 15.355, 65.1204),
    3: (390.1, 6.62, 80.664, 4.6, 2.3, 0.999, 102.7467),
}


def rows(d5, d9, s9, d20, d25):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (157.213, 3.3, (1.7495, 35.04)),  # 1
        (88.7, 9.09, (1.4931, 83.58)),
        (-302.925, 0.2, None),
        (87.864, 4.989, (1.4931, 83.58)),
        (235.117, d5, None),  # 5
        (-104.353, 1.8, (1.713, 53.93)),
        (71.982, 5.202, None),
        (104.848, 3.092, (1.7552, 27.51)),
        (-486.232, s9, None),
        (INF, d9 - s9, None),  # 10: stop
        (-93.851, 1.7, (1.713, 53.93)),
        (60.019, 1.982, None),
        (63.072, 2.988, (1.61293, 36.96)),
        (113.513, 2.683, None),
        (250.35, 3.188, (1.48749, 70.44)),  # 15
        (-58.125, 0.2, None),
        (69.535, 1.7, (1.84666, 23.82)),
        (36.86, 4.791, (1.5168, 64.2)),
        (-96.135, 0.2, None),
        (44.043, 3.692, (1.48749, 70.44)),  # 20
        (-150.605, d20, None),
        (142.369, 1.7, (1.7545, 51.57)),
        (32.415, 4.278, None),
        (-154.466, 4.486, (1.67339, 29.25)),
        (-21.3, 1.8, (1.713, 53.93)),  # 25
        (283.83, d25, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5633759A/embodiment-2")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
