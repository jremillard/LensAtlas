"""US5132845A/embodiment-3: microscope objective, 20 elements, 0.72 mm, NA 0.9. Optiland 0.7.1.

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
    (-26.2158, 1.0, 1.74),  # 1
    (1.8357, 2.2, 1.56907),
    (-2.8023, 0.2, None),
    (-9.5193, 0.8, 1.883),
    (2.7181, 2.0347, None),  # 5
    (93.2491, 1.8, 1.80518),
    (-3.3446, 0.7, 1.6779),
    (3.5099, 2.0, 1.80518),
    (-11.5789, 1.3, None),
    (-3.6078, 0.8, 1.6134),  # 10
    (-9.7428, 2.7, 1.618),
    (-5.6648, 0.9411, None),
    (7.7316, 0.9, 1.6134),
    (4.2571, 1.3977, None),
    (-11.5932, 0.9, 1.74),  # 15
    (9.7984, 2.8, 1.56907),
    (-9.7501, 0.002, None),
    (60.9076, 3.6, 1.56907),
    (-13.6144, 1.0, 1.7185),
    (INF, 2.3, 1.56907),  # 20
    (-11.4193, 0.1, None),
    (14.2077, 3.0, 1.56907),
    (-10.2836, 1.0, 1.6134),
    (5.4308, 4.4, 1.43875),
    (-21.4182, 0.05, None),  # 25
    (8.2617, 4.5, 1.618),
    (-5.5305, 0.7, 1.6134),
    (-22.4188, 0.1, None),
    (2.6043, 2.7, 1.6779),
    (3.2931, 0.6744, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5132845A/embodiment-3")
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
