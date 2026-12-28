"""US4443070A/embodiment-1: camera lens, 7 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (88.811, 8.73, (1.7725, 49.62)),  # 1
    (468.027, 0.21, None),
    (48.472, 9.23, (1.744, 44.87)),
    (77.06, 4.91, None),
    (104.392, 3.03, (1.68893, 31.16)),  # 5
    (32.532, 15.0, None),
    (INF, 14.77, None),  # 7: stop
    (-32.861, 2.04, (1.7552, 27.53)),
    (277.302, 12.84, (1.8061, 40.74)),
    (-56.417, 0.21, None),  # 10
    (-152.163, 8.24, (1.8042, 46.5)),
    (-58.55, 0.19, None),
    (290.78, 6.21, (1.72, 50.34)),
    (-210.359, 73.78, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4443070A/embodiment-1")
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
