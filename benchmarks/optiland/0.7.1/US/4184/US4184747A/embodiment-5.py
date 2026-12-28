"""US4184747A/embodiment-5: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius, thickness, index
    (-1.2791, 0.2571, 1.62041),  # 1
    (5.1345, 1.0616, 1.72),
    (-2.1639, 4.4418, None),
    (4.087, 0.732, 1.4925),
    (-2.3318, 0.2252, 1.80741),  # 5
    (-20.6541, 0.0385, None),
    (2.3255, 0.8805, 1.4925),
    (-1.9544, 0.1969, 1.57501),
    (14.7577, 0.0243, None),
    (1.5447, 0.3783, 1.4925),  # 10
    (12.5765, 0.0243, None),
    (1.0892, 1.1176, 1.804),
    (0.6121, 0.1801, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4184747A/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
