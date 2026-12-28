"""US9664886B2/table-8: microscope tube lens, 7 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.4988

ROWS = [  # radius, thickness, index
    (INF, 162.2, None),  # 1
    (89.9591, 23.7981, 1.497),
    (158.2414, 1.0, None),
    (50.3216, 18.0151, 1.497),
    (-95.0291, 23.0142, 1.51633),  # 5
    (32.3459, 10.4065, None),
    (-49.5543, 6.4182, 1.72047),
    (99.1751, 5.5, 1.43875),
    (-93.5214, 1.0, None),
    (-132.5229, 4.246, 1.59522),  # 10
    (-51.027, 1.0, None),
    (65.2304, 20.0785, 1.85026),
    (180.1594, 101.935897, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9664886B2/table-8")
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
