"""US7158310B2/embodiment-2: microscope objective, 8 elements, 45 mm, NA 0.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (20.2479, 4.6804, 1.43875),  # 1
    (-18.2063, 1.8817, 1.48749),
    (69.4925, 0.2325, None),
    (12.9154, 4.8401, 1.497),
    (INF, 0.3451, None),  # 5
    (7.3261, 3.3001, 1.43875),
    (48.905, 1.7801, 1.741),
    (4.6759, 5.0902, None),
    (-7.7218, 1.4762, 1.741),
    (10.6413, 8.0333, 1.497),  # 10
    (-13.2301, 1.0057, None),
    (16.3327, 2.5851, 1.51633),
    (-22.0338, 13.128, None),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7158310B2/embodiment-2")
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


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
