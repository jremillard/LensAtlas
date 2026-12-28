"""US4062630A/example-5: telephoto lens, 6 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (58.015, 8.22, (1.717, 48.1)),  # 1
    (311.111, 0.37, None),
    (38.148, 2.74, (1.62606, 39.1)),
    (22.593, 13.26, (1.58913, 61.2)),
    (200, 2.59, None),  # 5
    (INF, 8.89, (1.74, 28.2)),
    (-34.815, 1.19, (1.71736, 29.5)),
    (22.797, 8.73, None),
    (INF, 16.38, None),  # 9: stop
    (63.661, 8.89, (1.71736, 29.5)),  # 10
    (624.694, 29.22, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4062630A/example-5")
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
