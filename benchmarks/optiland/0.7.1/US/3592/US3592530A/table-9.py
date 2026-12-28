"""US3592530A/table-9: microscope objective, 7 elements, 4.53 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here
EPD = 5.8869

ROWS = [  # radius, thickness, index
    (-11.47, 1.2, 1.62985),  # 1
    (-16.759, 0.3, None),
    (INF, 1.5, 1.72311),
    (-40.328, 30.35, None),
    (9.5, 2.0, 1.57086),  # 5
    (-7.924, 0.9, 1.79192),
    (INF, 1.5, None),
    (5.081, 2.12, 1.5201),
    (-18.793, 0.8, 1.79192),
    (51.111, 0.3, None),  # 10
    (2.922, 3.56, 1.72311),
    (2.45, 0.312, None),
    (INF, 0.17, 1.52491),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3592530A/table-9")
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
