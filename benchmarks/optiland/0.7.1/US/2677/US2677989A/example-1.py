"""US2677989A/example-1: camera lens, 6 elements, 100 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.597, 4.33, (1.6676, 41.9)),  # 1
    (103.826, 0.19, None),
    (30.103, 9.14, (1.7015, 41.1)),
    (113.56, 0.04, None),
    (113.56, 3.46, (1.7552, 27.5)),  # 5
    (19.251, 11.2, None),
    (INF, 9.998, None),  # 7: stop
    (-21.522, 2.16, (1.5625, 42.8)),
    (-29.051, 0.04, None),
    (-133.027, 9.19, (1.6785, 55.5)),  # 10
    (-21.349, 3.03, (1.5695, 49.2)),
    (-37.551, 69.66, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2677989A/example-1")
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
