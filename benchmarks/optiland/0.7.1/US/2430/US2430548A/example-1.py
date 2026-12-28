"""US2430548A/example-1: camera lens, 6 elements, 100 mm, f/4. Optiland 0.7.1.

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
    (34, 3.28, (1.804, 41.6)),  # 1
    (65.1, 2.79, None),
    (27, 4.35, (1.498, 67)),
    (-143.4, 2.14, (1.617, 38.5)),
    (19.9, 2.236, None),  # 5
    (INF, 5.964, None),  # 6: stop
    (-43.4, 1.81, (1.541, 47.5)),
    (41, 3.61, (1.734, 51.1)),
    (-62.7, 0.66, None),
    (-77.6, 5.09, (1.804, 41.6)),  # 10
    (-54.4, 79.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2430548A/example-1")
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
