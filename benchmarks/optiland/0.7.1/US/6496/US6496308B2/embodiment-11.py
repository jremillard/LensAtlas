"""US6496308B2/embodiment-11: microscope relay lens, 5 elements, 55.651 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.95653

ROWS = [  # radius, thickness, index
    (INF, 13.679, None),  # 1
    (-26.706, 5.965, 1.69895),
    (74.14, 1.987, None),
    (139.326, 12.0, 1.48749),
    (-27.722, 5.356, None),  # 5
    (-92.405, 8.39, 1.80518),
    (513.709, 12.0, 1.713),
    (-61.407, 2.635, None),
    (74.608, 12.0, 1.48749),
    (-105.704, 90.029, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6496308B2/embodiment-11")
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
