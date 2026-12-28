"""US12724254B2/embodiment-4: microscope objective, 5 elements, 141.09 mm, NA 0.06366. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 17.9631

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (18.644, 9.253, 1.4378),
    (-28.145, 0.843, None),
    (-26.335, 6.59, 1.7292),
    (-133.706, 10.642, None),  # 5
    (-40.125, 1.0, 1.6477),
    (-26.808, 6.595, None),
    (-13.68, 10.0, 1.7725),
    (-56.002, 40.0, None),
    (90.69, 10.0, 1.7433),  # 10
    (-452.08, 25.789, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12724254B2/embodiment-4")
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
