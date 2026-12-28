"""US3902793A/objective-2: microscope objective, 9 elements, 1.83 mm, NA 1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.575

ROWS = [  # radius, thickness, index
    (-7.53, 1.8, 1.61328),  # 1
    (6.008, 2.1, 1.74054),
    (-55.43, 14.712, None),
    (22.77, 5.0, 1.48651),
    (-5.889, 1.2, 1.80491),  # 5
    (-26.543, 0.05, None),
    (8.298, 4.65, 1.48651),
    (-8.298, 1.2, 1.80491),
    (-15.779, 0.3, None),
    (6.077, 2.0, 1.78833),  # 10
    (11.255, 0.02, None),
    (2.856, 2.92, 1.96028),
    (1.5, 0.625, 1.517),
    (INF, 0.3316, 1.515),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US3902793A/objective-2")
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
