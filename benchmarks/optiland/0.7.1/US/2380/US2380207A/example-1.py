"""US2380207A/example-1: camera lens, 5 elements, 100 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 100 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (16, 4.8, (1.498, 67)),  # 1
    (-51.3, 1.3, (1.656, 40.5)),
    (49.3, 9.0, None),
    (INF, 12.1, None),  # 4: stop
    (-11, 1.0, (1.5, 61.6)),  # 5
    (-73.4, 1.5, (1.755, 47.2)),
    (-30.8, 0.05, None),
    (508, 1.2, (1.755, 47.2)),
    (-79.8, 53.2, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2380207A/example-1")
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
