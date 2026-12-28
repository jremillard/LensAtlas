"""US7158310B2/embodiment-1: microscope objective, 8 elements, 45 mm, NA 0.16. Optiland 0.7.1.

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
    (24.9502, 4.2171, 1.497),  # 1
    (-15.5159, 1.2469, 1.48749),
    (56.7065, 0.35, None),
    (11.3589, 4.7695, 1.497),
    (269.1995, 0.2307, None),  # 5
    (7.5362, 3.2971, 1.43875),
    (-511.8307, 1.8582, 1.7725),
    (4.8583, 4.9712, None),
    (-7.6802, 1.4037, 1.741),
    (11.4327, 8.3841, 1.497),  # 10
    (-11.9099, 1.1909, None),
    (18.0816, 3.3114, 1.51633),
    (-23.51, 13.327, None),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7158310B2/embodiment-1")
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
