"""US4505553A/embodiment-1: microscope objective, 11 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.125029

ROWS = [  # radius, thickness, index
    (-2.3284, 0.4886, 1.762),  # 1
    (2.0551, 1.1751, 1.84666),
    (-23.0151, 1.5622, None),
    (41.117, 0.47, 1.651),
    (2.7662, 2.7035, 1.43389),  # 5
    (-2.6595, 0.5288, 1.6134),
    (-5.083, 0.0588, None),
    (10.0795, 1.4515, 1.43389),
    (-9.7082, 0.0588, None),
    (4.5466, 2.3913, 1.43389),  # 10
    (-4.8696, 0.899, 1.6445),
    (2.9005, 2.153, 1.617),
    (-7.6294, 0.0588, None),
    (2.6031, 1.1463, 1.497),
    (4.3047, 0.0495, None),  # 15
    (1.0788, 1.2472, 1.618),
    (0.8312, 0.338, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4505553A/embodiment-1")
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


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
