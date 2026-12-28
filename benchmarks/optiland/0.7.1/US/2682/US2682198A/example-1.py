"""US2682198A/example-1: camera lens, 6 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.9, 11.0, (1.6968, 56.1)),  # 1
    (179.3, 1.5, None),
    (53.67, 12.5, (1.7445, 45.8)),
    (176.4, 3.5, (1.617, 36.6)),
    (28.74, 8.448, None),  # 5
    (INF, 9.052, None),  # 6: stop
    (-27.89, 3.5, (1.689, 30.9)),
    (-350.7, 13.0, (1.734, 51.1)),
    (-37.9, 1.3, None),
    (184.8, 10.2, (1.6968, 56.1)),  # 10
    (-121.3, 71.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2682198A/example-1")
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
