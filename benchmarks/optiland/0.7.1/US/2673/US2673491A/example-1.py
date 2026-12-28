"""US2673491A/example-1: camera lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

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
    (0.5895, 0.07516, (1.67125, 47.1)),  # 1
    (1.69657, 0.00236, None),
    (0.38554, 0.08053, (1.67125, 47.1)),
    (0.81537, 0.0655, (1.69842, 30.1)),
    (0.25502, 0.10931, None),  # 5
    (INF, 0.09481, None),  # 6: stop
    (-0.28992, 0.02362, (1.60266, 38.4)),
    (0.81537, 0.12134, (1.65953, 57)),
    (-0.40771, 0.00376, None),
    (8.74182, 0.06443, (1.7174, 48.1)),  # 10
    (-0.79459, 0.71436, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2673491A/example-1")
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
