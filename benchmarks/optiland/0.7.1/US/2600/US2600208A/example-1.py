"""US2600208A/example-1: telephoto lens, 5 elements, 1 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.4902, 0.078, (1.589, 61.2)),  # 1
    (7.692, 0.001, None),
    (0.3876, 0.14, (1.589, 61.2)),
    (-1.1111, 0.04, (1.667, 35.6)),
    (0.4351, 0.037, None),  # 5
    (-1.8519, 0.027, (1.7, 30.3)),
    (0.3175, 0.04, None),
    (INF, 0.03, None),  # 8: stop
    (1.1765, 0.057, (1.717, 29.4)),
    (-0.6297, 0.566, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2600208A/example-1")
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
