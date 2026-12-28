"""US4146304A/embodiment-3: microscope objective, 5 elements, 1 mm, NA 0.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.26

ROWS = [  # radius, thickness, index
    (0.7544, 0.095, 1.48749),  # 1
    (-10.1088, 0.0027, None),
    (0.3576, 0.1771, 1.497),
    (-0.9615, 0.2006, 1.63636),
    (0.2325, 0.0959, None),  # 5
    (0.5093, 0.1396, 1.74),
    (-1.4099, 3e-05, None),
    (-0.6692, 0.0697, 1.48749),
    (0.8971, 0.5199, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4146304A/embodiment-3")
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
