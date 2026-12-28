"""US6384975B1/example-1: telephoto lens, 12 elements, 133.82 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 133.82 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (78.98, 6.0, (1.51633, 64.2)),  # 1
    (7666.28, 0.2, None),
    (68.62, 5.5, (1.51633, 64.2)),
    (606.3, 0.2, None),
    (61.94, 8.0, (1.51633, 64.2)),  # 5
    (-420.18, 2.0, (1.80518, 25.4)),
    (81.18, 20.0, None),
    (307.55, 3.0, (1.80518, 25.4)),  # 8: stop
    (-114.08, 1.5, (1.7725, 49.6)),
    (49.9, 13.0, None),  # 10
    (272.59, 3.0, (1.76182, 26.5)),
    (-40.5, 1.3, (1.51742, 52.4)),
    (64.23, 1.5, None),
    (-119.76, 1.3, (1.7725, 49.6)),
    (46.25, 4.0, None),  # 15
    (99.04, 3.0, (1.7725, 49.6)),
    (-126.36, 0.2, None),
    (59.37, 5.0, (1.7725, 49.6)),
    (-42.57, 1.3, (1.80518, 25.4)),
    (736.42, 50.68, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6384975B1/example-1")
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
