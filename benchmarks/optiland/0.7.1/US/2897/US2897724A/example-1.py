"""US2897724A/example-1: camera lens, 8 elements, 100 mm, f/0.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 0.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (172, 14.93, (1.72275, 37.8)),  # 1
    (763.9, 0.77, None),
    (75.81, 28.56, (1.69116, 54)),
    (2029, 4.95, (1.59551, 39)),
    (46.06, 17.55, None),  # 5
    (INF, 17.0, None),  # 6: stop
    (-44.59, 4.95, (1.68375, 31.3)),
    (174.7, 31.78, (1.69689, 55.45)),
    (-67.79, 0.77, None),
    (261.4, 14.66, (1.69689, 55.45)),  # 10
    (-324.4, 0.77, None),
    (107.5, 19.19, (1.69689, 55.45)),
    (-154.1, 3.07, (1.7211, 28.9)),
    (-959.7, 61.84, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2897724A/example-1")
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
