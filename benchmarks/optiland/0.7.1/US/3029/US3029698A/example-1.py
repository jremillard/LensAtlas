"""US3029698A/example-1: camera lens, 6 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.73853, 0.12463, (1.72, 50.31)),  # 1
    (2.26782, 0.00103, None),
    (0.31446, 0.09801, (1.6583, 57.29)),
    (0.62268, 0.01642, (1.65446, 33.79)),
    (0.23665, 0.1382, None),  # 5
    (INF, 0.13998, None),  # 6: stop
    (-0.31542, 0.03665, (1.69895, 30.05)),
    (-5.25016, 0.09698, (1.691, 54.8)),
    (-0.3915, 0.00341, None),
    (5.42416, 0.05961, (1.7495, 35)),  # 10
    (-0.92029, 0.63664, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3029698A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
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
