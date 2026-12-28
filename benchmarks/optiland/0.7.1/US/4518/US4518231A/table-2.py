"""US4518231A/table-2: stereo microscope objective, 4 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 4.9944

ROWS = [  # radius, thickness, index
    (-30.5, 15.0, 1.61772),  # 1
    (-38.1, 0.2, None),
    (538.6, 6.7, 1.58913),
    (-109.0, 0.2, None),
    (124.1, 9.7, 1.58599),  # 5
    (-84.7, 4.0, 1.7618),
    (INF, 108.7, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US4518231A/table-2")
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
