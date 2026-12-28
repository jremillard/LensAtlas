"""US12710633B2/example-2: microscope objective, 15 elements, 20 mm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 34

ROWS = [  # radius, thickness, index
    (26.266, 9.0, 1.7495),  # 1
    (120.465, 1.5, 1.5407),
    (17.876, 9.0, None),
    (-36.639, 3.5, 1.816),
    (31.604, 8.0, 1.4978),  # 5
    (-75.627, 0.3, None),
    (40.229, 8.5, 1.4978),
    (-74.995, 0.2, None),
    (36.256, 10.5, 1.4339),
    (-41.499, 1.5, 1.816),  # 10
    (-284.159, 0.2, None),
    (70.031, 7.8, 1.4978),
    (-54.987, 1.2, 1.623),
    (39.999, 7.0, 1.4978),
    (-66.659, 0.2, None),  # 15
    (19.999, 8.0, 1.5691),
    (-49.596, 1.2, 1.734),
    (40.27, 0.2, None),
    (22.0, 4.5, 1.618),
    (35.409, 0.2, None),  # 20
    (8.975, 6.0, 2.001),
    (3.31, 3.0, 1.4585),
    (INF, 2.57, 1.33),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12710633B2/example-2")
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
