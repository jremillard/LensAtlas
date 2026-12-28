"""US2824495A/example-1: camera lens, 7 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (101.14, 4.94, (1.6228, 56.9)),  # 1
    (56.47, 12.79, None),
    (146.22, 4.8, (1.623, 58.1)),
    (65.26, 45.05, None),
    (110.07, 16.53, (1.6261, 39.1)),  # 5
    (-188.08, 0.53, None),
    (51.35, 6.8, (1.4707, 67.2)),
    (173.06, 11.97, None),
    (INF, 4.0, None),  # 9: stop
    (-105.23, 3.85, (1.699, 30.1)),  # 10
    (56.09, 4.48, None),
    (219.09, 3.19, (1.6727, 32.2)),
    (141.28, 11.21, (1.6779, 55.3)),
    (-55.6, 130.36, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2824495A/example-1")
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
