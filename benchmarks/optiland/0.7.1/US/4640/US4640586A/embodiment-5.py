"""US4640586A/embodiment-5: stereo microscope objective, 7 elements, 49.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.24742

ROWS = [  # radius, thickness, index
    (215.374, 6.0, 1.72),  # 1
    (-149.6, 7.0, None),
    (-29.424, 4.6, 1.71852),
    (75.023, 16.1, 1.64769),
    (-35.162, 0.2, None),  # 5
    (64.058, 12.2, 1.497),
    (-64.058, 4.4, 1.6765),
    (44.106, 4.1, None),
    (92.646, 6.9, 1.497),
    (-146.175, 0.2, None),  # 10
    (40.922, 13.0, 1.48749),
    (-116.54, 42.29, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4640586A/embodiment-5")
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
