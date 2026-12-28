"""US7158310B2/table-5: microscope objective, 9 elements, 18 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius, thickness, index
    (17.1112, 3.238, 1.497),  # 1
    (INF, 0.13, None),
    (10.794, 4.0903, 1.43875),
    (-116.2141, 3.5673, 1.51633),
    (5.4188, 5.511, None),  # 5
    (-7.4855, 1.8214, 1.55836),
    (10.9268, 3.6935, 1.43875),
    (-9.3475, 5.4744, None),
    (INF, 3.6235, 1.43875),
    (-11.1707, 1.11, None),  # 10
    (18.9259, 4.1851, 1.56907),
    (-177.085, 0.2125, None),
    (7.1299, 3.0905, 1.497),
    (-71.8587, 2.982, 1.673),
    (5.9965, 3.949, None),  # 15
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7158310B2/table-5")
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
