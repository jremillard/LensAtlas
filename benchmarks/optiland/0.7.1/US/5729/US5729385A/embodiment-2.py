"""US5729385A/embodiment-2: relay lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 1.0

ROWS = [  # radius, thickness, index
    (41.314, 3.52, 1.48749),  # 1
    (-367.18, 1.2, None),
    (163.098, 3.7, 1.48749),
    (-49.09, 3.15, 1.69895),
    (-197.059, 16.13, None),  # 5
    (-95.011, 2.5, 1.84666),
    (-34.138, 1.8, 1.72916),
    (39.369, 10.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5729385A/embodiment-2")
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


def beam_ratio(lens):
    """Height of the entering marginal ray divided by that at the last surface."""
    y, _ = lens.paraxial.marginal_ray()
    return abs(value(y[1]) / value(y[-2]))


lens = build(ROWS, EPD)
out = {}
out["m"] = 1 / beam_ratio(lens)
print(json.dumps(out))
