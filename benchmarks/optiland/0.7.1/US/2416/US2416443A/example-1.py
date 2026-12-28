"""US2416443A/example-1: camera lens, 5 elements, 100 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.36, 7.45, (1.506, 57)),  # 1
    (815, 0.0, None),
    (33.16, 13.57, (1.506, 57)),
    (-125.5, 1.69, (1.591, 31)),
    (39.76, 3.75, None),  # 5
    (-183.4, 1.69, (1.591, 31)),
    (28.41, 6.5, None),  # 7: stop
    (74.52, 6.4, (1.591, 31)),
    (-67.57, 59.61, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2416443A/example-1")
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
