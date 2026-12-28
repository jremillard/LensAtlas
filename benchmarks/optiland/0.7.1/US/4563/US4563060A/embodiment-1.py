"""US4563060A/embodiment-1: microscope objective, 10 elements, 1 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius, thickness, index
    (-0.7274, 0.239, 1.62094),  # 1
    (10.9735, 0.302, 1.80514),
    (-1.0679, 0.013, None),
    (0.7436, 0.315, 1.497),
    (1.9544, 0.151, 1.73997),  # 5
    (0.6617, 0.44, None),
    (-0.6749, 0.365, 1.73997),
    (1.5431, 0.554, 1.497),
    (-1.2709, 0.088, None),
    (3.6045, 0.189, 1.6889),  # 10
    (2.6012, 0.491, 1.497),
    (-2.165, 0.214, None),
    (2.4991, 0.403, 1.497),
    (-6.9456, 0.024, None),
    (1.4178, 0.315, 1.77248),  # 15
    (2.4858, 1.421, None),
    (INF, 0.126, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4563060A/embodiment-1")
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
