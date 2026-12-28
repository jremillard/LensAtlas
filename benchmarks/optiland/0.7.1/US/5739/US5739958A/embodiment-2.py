"""US5739958A/embodiment-2: microscope objective, 11 elements, 3 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius, thickness, index
    (55.8895, 2.0, 1.84666),  # 1
    (-7.7796, 0.9, 1.6765),
    (16.3696, 10.567, None),
    (-3.156, 3.1816, 1.6134),
    (INF, 5.6637, 1.497),  # 5
    (-6.4644, 0.2, None),
    (50.7371, 1.04, 1.883),
    (8.2659, 3.5, 1.43875),
    (-19.1216, 0.8385, None),
    (9.5328, 4.5, 1.43875),  # 10
    (-12.8924, 0.8, 1.57041),
    (7.2265, 4.5, 1.43875),
    (-19.2425, 0.9481, None),
    (9.1673, 2.8, 1.497),
    (61.9075, 0.1016, None),  # 15
    (5.9568, 2.0, 1.883),
    (12.7415, 3.559, None),
    (INF, 1.2, 1.52289),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5739958A/embodiment-2")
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
