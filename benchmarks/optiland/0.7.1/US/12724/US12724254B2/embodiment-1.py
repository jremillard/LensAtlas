"""US12724254B2/embodiment-1: microscope objective, 5 elements, 133.2 mm, NA 0.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 15.9836

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (18.189, 5.02, 1.4378),
    (-27.749, 1.11, None),
    (-25.439, 1.0, 1.7292),
    (-100.395, 23.07, None),  # 5
    (-80.931, 1.34, 1.6477),
    (-34.573, 2.03, None),
    (-13.703, 1.0, 1.7725),
    (896.557, 36.11, None),
    (58.456, 2.95, 1.7433),  # 10
    (-148.914, 24.918, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12724254B2/embodiment-1")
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
