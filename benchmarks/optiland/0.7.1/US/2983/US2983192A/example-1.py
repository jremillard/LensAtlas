"""US2983192A/example-1: camera lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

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
    (0.629, 0.0821, (1.6935, 53.5)),  # 1
    (1.4124, 0.002, None),
    (0.3788, 0.109, (1.6935, 53.5)),
    (2, 0.0245, (1.60545, 38)),
    (0.2481, 0.1384, None),  # 5
    (INF, 0.137, None),  # 6: stop
    (-0.2528, 0.0246, (1.70035, 30.3)),
    (-1.8433, 0.00143, None),
    (-1.6313, 0.0918, (1.717, 47.9)),
    (-0.3143, 0.003, None),  # 10
    (5.5791, 0.067, (1.717, 47.9)),
    (-0.8779, 0.6932, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2983192A/example-1")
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
