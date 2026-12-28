"""US7050223B1/table-3: microscope objective, 18 elements, 1.33 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 2.4

ROWS = [  # radius, thickness, index
    (9.3744, 1.7, 1.508551),  # 1
    (-3.095, 1.01, 1.468033),
    (3.4258, 8.0, None),
    (-8.5312, 1.0, 1.508551),
    (3.8598, 2.32, 1.468033),  # 5
    (-2.8129, 1.0, 1.508551),
    (6.0761, 2.1332, None),
    (-70.4961, 1.5, 1.508551),
    (12.5815, 2.5, 1.468033),
    (-12.4177, 0.2, None),  # 10
    (36.7659, 2.5, 1.468033),
    (-9.4897, 0.1, None),
    (-97.3172, 1.5, 1.508551),
    (8.8498, 4.52, 1.468033),
    (-8.4487, 1.5, 1.508551),  # 15
    (-45.5404, 0.2, None),
    (13.2977, 3.91, 1.468033),
    (-11.0395, 1.5, 1.508551),
    (6.0823, 4.01, 1.468033),
    (-18.3192, 0.4, None),  # 20
    (5.7651, 4.01, 1.468033),
    (-7.1597, 1.2, 1.508551),
    (4.1758, 0.1, None),
    (2.5872, 1.783, 1.468033),
    (12.0535, 0.1, None),  # 25
    (1.0795, 1.0168, 1.508551),
    (1.0391, 0.3978, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7050223B1/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
