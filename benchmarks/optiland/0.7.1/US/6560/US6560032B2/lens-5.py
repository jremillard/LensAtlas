"""US6560032B2/lens-5: microscope objective, 13 elements, 2.79 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.812

ROWS = [  # radius, thickness, index
    (6.0653, 3.525, 1.7495),  # 1
    (-10.7669, 2.0011, 1.81554),
    (3.5474, 2.2048, None),
    (-3.1896, 4.0078, 1.52682),
    (14.1265, 4.3074, 1.497),  # 5
    (-6.4196, 0.1024, None),
    (12270.0, 1.1831, 1.52682),
    (7.4278, 7.0111, 1.43389),
    (-7.3882, 1.4027, 1.6134),
    (-15.5102, 0.12, None),  # 10
    (10.625, 6.708, 1.43389),
    (-10.5617, 1.5113, 1.65412),
    (7.9253, 6.0081, 1.6583),
    (-23.8819, 0.0983, None),
    (6.192, 3.0042, 1.617),  # 15
    (11.3443, 0.081, None),
    (3.4197, 3.7352, 1.883),
    (1.7503, 0.5907, 1.51633),
    (INF, 0.141, 1.51548),
    (INF, 0.17, 1.523),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6560032B2/lens-5")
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
