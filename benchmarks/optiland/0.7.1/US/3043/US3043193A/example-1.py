"""US3043193A/example-1: camera lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.65859, 0.07902, (1.69042, 54.8)),  # 1
    (1.60723, 0.00198, None),
    (0.3839, 0.13433, (1.61154, 58.86)),
    (12.49388, 0.03556, (1.58495, 40.65)),
    (0.25286, 0.1463, None),  # 5
    (INF, 0.15003, None),  # 6: stop
    (-0.30937, 0.03951, (1.67718, 32.26)),
    (-2.38763, 0.10668, (1.69042, 54.8)),
    (-0.41256, 0.00198, None),
    (1.88293, 0.13433, (1.69042, 54.8)),  # 10
    (-0.89091, 0.604, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3043193A/example-1")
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
