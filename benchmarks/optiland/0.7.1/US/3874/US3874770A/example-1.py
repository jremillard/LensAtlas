"""US3874770A/example-1: camera lens, 6 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (133.333, 5.556, (1.51454, 54.6)),  # 1
    (42.083, 22.222, None),
    (-258.333, 27.778, (1.5168, 64.2)),
    (-233.333, 0.278, None),
    (73.056, 37.5, (1.713, 53.9)),  # 5
    (-133.889, 4.891, None),
    (INF, 12.331, None),  # 7: stop
    (-59.028, 4.167, (1.71736, 29.5)),
    (116.667, 3.75, None),
    (-123.611, 7.5, (1.74443, 49.4)),  # 10
    (-49.167, 0.278, None),
    (277.778, 6.944, (1.62041, 60.3)),
    (-188.669, 107.289, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3874770A/example-1")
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
