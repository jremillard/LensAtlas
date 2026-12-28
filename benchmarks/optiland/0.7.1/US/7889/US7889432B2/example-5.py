"""US7889432B2/example-5: microscope objective, 15 elements, 5 mm, NA 1.1. Optiland 0.7.1.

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
    (10.90315, 5.68041, 1.67003),  # 1
    (-21.55605, 4.80118, 1.618),
    (6.4567, 3.77414, None),
    (-4.71243, 4.36481, 1.787971),
    (-13.99709, 5.20242, 1.49782),  # 5
    (-7.54958, 0.6, None),
    (-46.95408, 0.8001, 1.816),
    (28.32785, 6.19995, 1.433852),
    (-6.58877, 0.99998, 1.734),
    (-14.31125, 0.6, None),  # 10
    (13.39265, 6.91976, 1.433852),
    (-13.79936, 1.00029, 1.816),
    (48.558, 5.30051, 1.433852),
    (-14.83087, 0.1, None),
    (13.93067, 6.37195, 1.49782),  # 15
    (-13.84504, 0.8001, 1.7335),
    (-374.4696, 0.09999, None),
    (10.3028, 2.95022, 1.603001),
    (36.75295, 0.1, None),
    (4.74337, 4.5, 1.83481),  # 20
    (2.22352, 1.0, 1.458504),
    (INF, 0.8, 1.33255),
    (INF, 0.17, 1.52439),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7889432B2/example-5")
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
