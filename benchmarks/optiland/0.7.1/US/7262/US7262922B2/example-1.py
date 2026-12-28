"""US7262922B2/example-1: microscope objective, 16 elements, 3.339 mm, NA 1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.0136

ROWS = [  # radius, thickness, index
    (8.3147, 3.4, 1.65412),  # 1
    (INF, 5.406, 1.6968),
    (4.3737, 3.06, None),
    (-3.5807, 6.482, 1.56384),
    (60.0, 4.378, 1.49782),  # 5
    (-7.7784, 0.2, None),
    (-26.7738, 1.0, 1.6134),
    (12.3963, 6.81, 1.43385),
    (-8.935, 1.5, 1.755),
    (-12.7744, 0.2, None),  # 10
    (16.2293, 6.801, 1.43385),
    (-13.1388, 1.0, 1.64),
    (81.653, 1.0, None),
    (16.3408, 6.69, 1.43385),
    (-12.9423, 1.0, 1.56384),  # 15
    (-63.7879, 0.15, None),
    (11.4194, 7.085, 1.49782),
    (-11.5315, 1.0, 1.51742),
    (29.0367, 0.15, None),
    (6.3002, 2.65, 1.5924),  # 20
    (14.8612, 0.1, None),
    (3.0349, 2.8, 1.816),
    (1.1, 0.7, 1.4585),
    (29.3564, 0.27, 1.33249),
    (INF, 0.17, 1.52216),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7262922B2/example-1")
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
