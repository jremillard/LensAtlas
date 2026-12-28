"""US7136229B2/embodiment-2: stereo microscope objective, 5 elements, 78.5 mm, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here
EPD = 46.993

ROWS = [  # radius, thickness, index
    (-30.288, 4.0, 1.6164),  # 1
    (-769.5, 0.85, None),
    (-415.764, 16.0, 1.6203),
    (-42.475, 1.85, None),
    (105.075, 13.0, 1.4985),  # 5
    (-76.627, 0.15, None),
    (73.918, 12.0, 1.4985),
    (-160.878, 3.01, None),
    (-87.219, 4.0, 1.6164),
    (169.194, 77.3, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7136229B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
