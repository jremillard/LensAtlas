"""US9664886B2/table-1: microscope tube lens, 7 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.5006

ROWS = [  # radius, thickness, index
    (INF, 162.2, None),  # 1
    (63.8523, 9.3326, 1.497),
    (-1485.8995, 3.1666, None),
    (39.1423, 13.9864, 1.497),
    (-145.3496, 6.0, 1.51633),  # 5
    (26.8639, 20.2953, None),
    (-53.5928, 8.0905, 1.72047),
    (110.3106, 7.877, 1.43875),
    (-130.0, 14.8023, None),
    (-288.1082, 6.0, 1.59522),  # 10
    (-114.1428, 0.4703, None),
    (176.2945, 6.0, 1.85026),
    (-475.1754, 90.8598442, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9664886B2/table-1")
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
