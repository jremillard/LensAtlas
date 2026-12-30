"""Close-up attachment with its main lens, 0.454 to 1.085 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (9.3, 77.41758),
    2: (11.58, 127.2768),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (77.91, 6.95, 1.7725),  # 1
        (-500.0, 3.1, None),
        (-67.434, 2.7, 1.64769),
        (141.696, 3.71, None),
        (-77.134, 4.41, 1.834),  # 5
        (-48.983, 1.0, None),
        (46.5, 4.4, 1.72),
        (95.9, 0.2, None),
        (25.064, 4.8, 1.6779),
        (48.8, 2.8, 1.62004),  # 10
        (17.75, d11, None),
        (INF, 4.0, None),
        (-83.484, 2.5, 1.744),
        (-43.469, 3.45, None),
        (-28.598, 9.0, 1.74077),  # 15
        (-168.97, 10.0, 1.72),
        (-33.124, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6002533A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
out["f_attachment"] = focal_length(build(table[0:6]))
print(json.dumps(out))
