"""US7715118B2/embodiment-1: camera lens, 9 elements, 34.41 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 34.41 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.593, 3.2, (1.80518, 25.4)),  # 1
    (51.8, 0.44, None),
    (26.8, 1.68, (1.7859, 44.2)),
    (11.117, 11.89, None),
    (41.849, 5.97, (1.7725, 49.6)),  # 5
    (-14.155, 1.3, (1.54814, 45.8)),
    (87.954, 4.005, None),
    (INF, 4.425, None),  # 8: stop
    (-25.42, 1.2, (1.74077, 27.8)),
    (63.19, 1.2, None),  # 10
    (-76.294, 3.12, (1.62041, 60.3)),
    (-18.874, 0.2, None),
    (46.415, 3.22, (1.741, 52.7)),
    (-46.415, 1.0, None),
    (-265.321, 1.2, (1.7725, 49.6)),  # 15
    (38.543, 0.62, None),
    (61.3, 2.85, (1.54814, 45.8)),
    (-61.3, 38.72, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7715118B2/embodiment-1")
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
