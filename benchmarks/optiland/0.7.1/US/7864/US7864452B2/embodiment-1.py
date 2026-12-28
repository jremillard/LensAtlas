"""US7864452B2/embodiment-1: camera lens, 6 elements, 6.2 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 6.2 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (137.3, 2.0, (1.651, 55.89)),  # 1
    (19.7, 10.76, None),
    (-64.1, 1.96, (1.651, 55.89)),
    (32.3, 44.0, None),
    (44.5, 3.86, (1.722, 29.25)),  # 5
    (-14, 1.0, (1.836, 42.29)),
    (110.1, 25.5, None),
    (32.2, 2.06, (1.487, 70.09)),  # 8: stop
    (-8.86, 1.0, (1.785, 25.75)),
    (-14.2, 37.9, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7864452B2/embodiment-1")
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
