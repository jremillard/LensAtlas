"""Water immersion microscope objective with a moving group, 12.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.63  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.243, 3.88, 1.62033),  # 1
    (71.86, 0.58, None),
    (17.423, 3.36, 1.51872),
    (7.003, 6.15, None),
    (-8.036, 2.91, 1.64133),  # 5
    (16.302, 4.74, 1.53019),
    (-10.949, 0.8, None),
    (37.343, 4.15, 1.49845),
    (-11.192, 1.52, 1.64133),
    (-35.351, 6.53, None),  # 10
    (58.839, 2.7, 1.59447),
    (-21.326, 0.83, None),
    (10.146, 9.38, 1.80811),
    (4.02, 0.86, 1.46008),
    (INF, 2.5558, 1.33447),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10732395B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
