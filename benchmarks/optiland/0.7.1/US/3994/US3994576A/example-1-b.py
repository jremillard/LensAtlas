"""US3994576A/example-1-b: camera lens, 5 elements, 1 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 2.9

ROWS = [  # radius, thickness, index
    (0.39, 0.09, 1.681),  # 1
    (0.91453, 0.0014, None),
    (0.3515, 0.07, 1.72),
    (0.70339, 0.02844, None),
    (2.35386, 0.02055, 1.785),  # 5
    (0.25217, 0.10163, None),  # 6: stop
    (2.50017, 0.028999, 1.638),
    (0.32, 0.0, None),
    (0.32, 0.115965, 1.744),
    (-1.135, 0.6341, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3994576A/example-1-b")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
