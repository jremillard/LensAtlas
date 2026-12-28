"""US2518719A/example-1: camera lens, 4 elements, 100 mm, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 100 / 6.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.1, 4.78, (1.611, 57.2)),  # 1
    (47.5, 0.63, None),
    (19.4, 2.15, (1.649, 33.8)),
    (14, 5.0, None),
    (INF, 7.5, None),  # 5: stop
    (-18.5, 1.99, (1.649, 33.8)),
    (-33.7, 0.8, None),
    (-69.3, 6.36, (1.611, 58.8)),
    (-21.7, 90.25, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2518719A/example-1")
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
