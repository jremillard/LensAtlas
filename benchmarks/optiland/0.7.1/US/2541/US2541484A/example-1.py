"""US2541484A/example-1: camera lens, 6 elements, 100 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (170.91, 19.36, (1.517, 64.5)),  # 1
    (-76.88, 6.34, (1.649, 33.8)),
    (1608, 0.97, None),
    (79.53, 11.62, (1.744, 45.8)),
    (144.64, 53.98, None),  # 5
    (INF, 20.37, None),  # 6: stop
    (42.3, 16.54, (1.697, 56.2)),
    (-77.49, 4.13, (1.673, 32.2)),
    (121.34, 18.22, None),
    (-38.45, 2.07, (1.617, 36.6)),  # 10
    (-966.2, 10.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2541484A/example-1")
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
