"""US9664886B2/table-3: microscope tube lens, 7 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.5142

ROWS = [  # radius, thickness, index
    (INF, 162.0987, None),  # 1
    (96.8617, 8.2794, 1.497),
    (697.1144, 2.9741, None),
    (41.59, 14.0615, 1.497),
    (283.4336, 6.0, 1.51633),  # 5
    (31.9707, 20.3068, None),
    (-62.9229, 8.0051, 1.74951),
    (-920.5505, 7.7895, 1.43875),
    (-64.3308, 14.6329, None),
    (-283.2239, 5.8629, 1.59522),  # 10
    (-108.4929, 0.1694, None),
    (97.7459, 15.286, 1.85026),
    (136.8257, 110.782381, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9664886B2/table-3")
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
