"""US5434713A/embodiment-1: fisheye lens, 8 elements, 15.669 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 15.669 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (69.258, 1.7, (1.64, 60)),  # 1
    (15.165, 10.25, None),
    (130.505, 1.7, (1.62041, 60.1)),
    (14.794, 4.0, None),
    (32.412, 8.0, (1.62588, 35.7)),  # 5
    (-15.298, 9.0, (1.79668, 45.4)),
    (-38.75, 7.0, None),
    (INF, 3.9883, None),  # 8: stop
    (-81.004, 1.2, (1.58144, 40.8)),
    (24.002, 5.0, (1.51823, 58.9)),  # 10
    (-20.609, 0.1, None),
    (46.733, 5.5, (1.5186, 70)),
    (-19.219, 1.3, (1.7847, 26.1)),
    (-40.706, 0.88, None),
    (INF, 1.2, (1.5168, 64.1)),  # 15
    (INF, 38.5974, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5434713A/embodiment-1")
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
