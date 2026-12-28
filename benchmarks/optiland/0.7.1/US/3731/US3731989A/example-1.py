"""US3731989A/example-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (161.1, 4.2, (1.5168, 64.2)),  # 1
    (41.9, 27.8, None),
    (68.1, 36.1, (1.713, 53.9)),
    (-133.3, 8.0, None),
    (INF, 9.5, None),  # 5: stop
    (-58.3, 4.4, (1.74077, 27.5)),
    (143.6, 3.9, None),
    (-76.7, 7.2, (1.77279, 49.5)),
    (-46.4, 0.3, None),
    (305.6, 6.7, (1.713, 53.9)),  # 10
    (-109.95, 107.345, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3731989A/example-1")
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
