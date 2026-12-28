"""US5132845A/embodiment-4: microscope objective, 19 elements, 0.72 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.296

ROWS = [  # radius, thickness, index
    (-5.0651, 1.0, 1.74),  # 1
    (2.3533, 2.2, 1.56907),
    (-2.7556, 0.1479, None),
    (56.0085, 0.8, 1.883),
    (2.5497, 1.9, None),  # 5
    (9.1457, 1.8, 1.80518),
    (-4.0858, 0.7, 1.6779),
    (3.2786, 2.1, 1.80518),
    (100.7177, 1.4773, None),
    (15.8567, 1.0621, 1.6134),  # 10
    (5.2419, 1.3977, None),
    (-9.1286, 0.9, 1.6134),
    (4.7566, 4.9, 1.43875),
    (-3.3142, 1.0, 1.74),
    (-6.0131, 0.1893, None),  # 15
    (100.4672, 3.6, 1.56907),
    (-5.6572, 1.0, 1.6134),
    (63.6114, 3.1, 1.56907),
    (-11.6822, 0.1, None),
    (14.0673, 2.4, 1.56907),  # 20
    (73.9886, 1.0, 1.6134),
    (6.1745, 4.7, 1.43875),
    (-25.8366, 0.2, None),
    (7.2177, 4.5, 1.618),
    (-6.859, 0.7, 1.6134),  # 25
    (155.906, 0.1, None),
    (2.346, 1.77, 1.6779),
    (3.2257, 1.2558, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5132845A/embodiment-4")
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
