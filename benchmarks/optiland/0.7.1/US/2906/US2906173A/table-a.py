"""US2906173A/table-a: camera lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.99, 5.3, (1.5891, 61.2)),  # 1
    (68.52, 0.58, None),
    (25.99, 7.35, (1.4875, 70)),
    (-1122.44, 5.29, (1.6477, 33.9)),
    (20.73, 8.14, None),  # 5
    (INF, 8.0, None),  # 6: stop
    (-14.7, 1.06, (1.6134, 57.3)),
    (-22.99, 1.19, None),
    (-281.02, 2.05, (1.7215, 29.3)),
    (-49.11, 47.1, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2906173A/table-a")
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
