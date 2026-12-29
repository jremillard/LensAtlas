"""US7561339B2/embodiment-2: stereo microscope objective, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here
EPD = 47.0

ROWS = [  # radius, thickness, index
    (-51.9582, 4.0, 1.61664),  # 1
    (107.4637, 12.0, 1.48794),
    (-71.2767, 0.05, None),
    (191.127, 12.0, 1.66883),
    (-244.083, 0.4, None),  # 5
    (77.7439, 16.06, 1.53019),
    (-344.713, 8.158, None),
    (88.2252, 4.0, 1.61664),
    (30.0675, 14.46, 1.48794),
    (258.513, 61.806, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7561339B2/embodiment-2")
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


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
