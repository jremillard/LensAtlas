"""US2548569A/example-1: camera lens, 8 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (196.1, 37.6, (1.755, 47.2)),  # 1
    (-496, 13.7, (1.501, 56.5)),
    (76.2, 6.1, None),
    (93.95, 14.4, (1.617, 38.5)),
    (57.38, 148.9, None),  # 5
    (INF, 22.0, None),  # 6: stop
    (410.2, 20.5, (1.734, 51.1)),
    (-243.4, 6.8, None),
    (2139, 27.3, (1.517, 64.5)),
    (-82.91, 9.6, (1.689, 30.9)),  # 10
    (-128.1, 15.6, None),
    (128.1, 29.3, (1.501, 56.5)),
    (-81.25, 9.8, (1.649, 33.8)),
    (282.5, 109.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2548569A/example-1")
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
