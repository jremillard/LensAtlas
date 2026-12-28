"""US3884556A/embodiment-4: camera lens, 8 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.9929, 0.2032, (1.7234, 38)),  # 1
    (2.9465, 0.0041, None),
    (1.7084, 0.061, (1.6228, 57.1)),
    (0.4157, 0.1557, None),
    (1.3437, 0.061, (1.713, 54)),  # 5
    (0.4614, 0.1642, None),
    (0.8417, 0.3711, (1.6141, 55)),
    (-1.8323, 0.02837, None),
    (INF, 0.07443, None),  # 9: stop
    (-4.5279, 0.2536, (1.7618, 27.1)),  # 10
    (-0.4098, 0.0549, (1.8052, 25.4)),
    (2.378, 0.05, None),
    (-2.3062, 0.1016, (1.618, 63.4)),
    (-0.6202, 0.0061, None),
    (39.7139, 0.0976, (1.618, 63.4)),  # 15
    (-1.1628, 1.5318, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3884556A/embodiment-4")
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
