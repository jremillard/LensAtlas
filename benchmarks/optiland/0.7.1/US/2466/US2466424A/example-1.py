"""US2466424A/example-1: camera lens, 7 elements, 100 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.6, 6.2, (1.62, 60.3)),  # 1
    (103.6, 2.7, None),
    (31.9, 6.0, (1.697, 56.1)),
    (150, 4.2, (1.575, 41.4)),
    (22.2, 7.8, None),  # 5
    (INF, 4.0, None),  # 6: stop
    (-30, 4.1, (1.575, 41.4)),
    (184.2, 6.3, (1.638, 55.5)),
    (-42.6, 0.65, None),
    (INF, 5.5, (1.744, 45.8)),  # 10
    (-33.9, 2.1, (1.605, 38)),
    (-123.8, 75.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2466424A/example-1")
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
