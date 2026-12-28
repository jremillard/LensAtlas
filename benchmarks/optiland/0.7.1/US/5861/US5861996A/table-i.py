"""US5861996A/table-i: microscope objective, 12 elements, 3.33 mm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.661

ROWS = [  # radius, thickness, index
    (-9.4, 1.5, 1.60311),  # 1
    (5.99, 3.0, 1.60342),
    (-20.31, 20.0, None),
    (-27.51, 3.0, 1.552),
    (10.85, 5.5, 1.43388),  # 5
    (-13.0, 0.1, None),
    (227.92, 4.0, 1.50137),
    (-11.36, 1.5, 1.6968),
    (-101.56, 2.0, None),
    (17.9, 5.0, 1.43388),  # 10
    (-13.74, 1.0, 1.60342),
    (-282.79, 0.1, None),
    (12.45, 6.0, 1.49782),
    (-12.45, 1.0, 1.552),
    (161.47, 0.2, None),  # 15
    (9.2, 3.0, 1.49782),
    (40.42, 0.2, None),
    (3.9, 4.75, 1.60311),
    (2.32, 0.85, None),
    (INF, 0.17, 1.522),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5861996A/table-i")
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
