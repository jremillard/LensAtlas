"""US7317581B2/embodiment-9: camera lens, 10 elements, 10.36 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.36 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.388, 1.9, (1.6968, 55.5)),  # 1
    (21, 10.88, None),
    (64, 1.5, (1.7725, 49.6)),
    (15.117, 7.4, None),
    (-141.5, 1.5, (1.883, 40.8)),  # 5
    (24.33, 0.7, None),
    (21.4, 9.7, (1.71736, 29.5)),
    (-15.898, 1.5, (1.883, 40.8)),
    (-76.53, 13.6, None),
    (44.435, 7.0, (1.66998, 39.3)),  # 10
    (-430.16, 1.5, None),
    (INF, 1.5, None),  # 12: stop
    (33.6, 7.44, (1.497, 81.6)),
    (-11.78, 2.81, (1.883, 40.8)),
    (-28.09, 1.0, None),  # 15
    (-185.512, 2.98, (1.76182, 26.5)),
    (33.66, 0.45, None),
    (85, 2.97, (1.6968, 55.5)),
    (-20.382, 39.63, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7317581B2/embodiment-9")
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
