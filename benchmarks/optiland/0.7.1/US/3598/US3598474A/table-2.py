"""US3598474A/table-2: oil immersion microscope objective, 9 elements, 1.8277 mm, NA 1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 4.5714

ROWS = [  # radius, thickness, index
    (-7.807, 1.807, 1.61328),  # 1
    (6.316, 2.134, 1.75496),
    (-57.458, 15.209, None),
    (24.331, 5.073, 1.48651),
    (-5.821, 1.165, 1.80491),  # 5
    (-25.988, 0.051, None),
    (8.142, 4.678, 1.48651),
    (-8.142, 1.225, 1.80491),
    (-15.997, 0.3, None),
    (6.179, 2.044, 1.78833),  # 10
    (11.187, 0.02, None),
    (2.788, 2.919, 1.96028),
    (1.6535, 0.58, 1.517),
    (INF, 0.31, 1.515),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US3598474A/table-2")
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
