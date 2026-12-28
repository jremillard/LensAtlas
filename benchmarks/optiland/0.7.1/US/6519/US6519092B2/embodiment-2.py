"""US6519092B2/embodiment-2: microscope objective, 15 elements, 2 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.6

ROWS = [  # radius, thickness, index
    (-11.351, 1.0, 1.77279),  # 1
    (7.822, 3.0, 1.80518),
    (-7.657, 1.0, 1.77279),
    (115.034, 13.659, None),
    (-20.929, 1.5, 1.67163),  # 5
    (24.314, 5.74, 1.43385),
    (-9.019, 1.5, 1.7495),
    (-13.722, 0.2, None),
    (28.918, 7.597, 1.43385),
    (-11.981, 1.0, 1.61266),  # 10
    (-25.434, 0.2, None),
    (16.862, 8.227, 1.43385),
    (-18.68, 1.0, 1.60342),
    (151.459, 0.2, None),
    (12.157, 7.77, 1.49782),  # 15
    (-20.752, 1.0, 1.52682),
    (28.872, 0.15, None),
    (6.818, 3.261, 1.603),
    (12.476, 0.1, None),
    (3.32, 3.3, 2.0224),  # 20
    (1.113, 0.6, 1.51823),
    (INF, 0.15, 1.51536),
    (INF, 0.17, 1.52216),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6519092B2/embodiment-2")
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
