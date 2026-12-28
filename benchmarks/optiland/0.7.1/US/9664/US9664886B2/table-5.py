"""US9664886B2/table-5: microscope tube lens, 7 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.5025

ROWS = [  # radius, thickness, index
    (INF, 222.2, None),  # 1
    (117.8297, 9.5763, 1.43875),
    (-49640.0, 3.6719, None),
    (59.5431, 13.9171, 1.618),
    (233.3093, 6.0, 1.51633),  # 5
    (42.9641, 21.3163, None),
    (-78.9796, 8.1503, 1.72047),
    (-2823.7449, 7.9336, 1.43875),
    (-65.9063, 14.9811, None),
    (-282.8478, 6.0675, 1.497),  # 10
    (-161.8049, 0.7369, None),
    (152.7821, 28.6118, 1.83481),
    (328.6289, 105.075038, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9664886B2/table-5")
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
