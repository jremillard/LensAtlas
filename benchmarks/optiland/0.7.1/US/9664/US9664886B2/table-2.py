"""US9664886B2/table-2: microscope tube lens, 7 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.5002

ROWS = [  # radius, thickness, index
    (INF, 162.2, None),  # 1
    (120.7472, 13.1775, 1.43875),
    (-163.0581, 9.7301, None),
    (41.4285, 14.5537, 1.497),
    (50.0, 6.4656, 1.51742),  # 5
    (30.8345, 10.7507, None),
    (-53.095, 8.117, 1.8),
    (-187.8877, 7.8669, 1.43875),
    (-124.275, 14.613, None),
    (-252.1032, 5.947, 1.59522),  # 10
    (-78.0578, 0.6331, None),
    (351.1311, 6.0, 1.85026),
    (-2039.4189, 107.0890528, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9664886B2/table-2")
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
