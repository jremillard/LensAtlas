"""US7889432B2/example-3: microscope objective, 15 elements, 5 mm, NA 1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11

ROWS = [  # radius, thickness, index
    (11.3802, 5.68041, 1.67003),  # 1
    (-19.7088, 4.80118, 1.603001),
    (6.67493, 3.77414, None),
    (-4.91292, 4.36481, 1.787971),
    (-23.28817, 5.20242, 1.49782),  # 5
    (-7.59369, 0.6, None),
    (-80.82453, 0.8001, 1.816),
    (29.95761, 6.19995, 1.433852),
    (-6.77475, 0.99998, 1.734),
    (-15.84663, 0.6, None),  # 10
    (14.32769, 6.91976, 1.433852),
    (-13.06968, 1.00029, 1.816),
    (93.15791, 5.30051, 1.433852),
    (-14.26146, 0.1, None),
    (13.76313, 6.37195, 1.49782),  # 15
    (-14.34543, 0.8001, 1.7335),
    (2069.54142, 0.1, None),
    (10.25523, 2.95022, 1.603001),
    (41.7768, 0.1, None),
    (4.82991, 4.5, 1.83481),  # 20
    (2.22844, 1.0, 1.458504),
    (INF, 0.8, 1.33255),
    (INF, 0.17, 1.52439),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7889432B2/example-3")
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
