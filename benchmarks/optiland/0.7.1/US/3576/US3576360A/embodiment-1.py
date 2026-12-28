"""US3576360A/embodiment-1: camera lens, 9 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (129.722, 5.833, (1.56883, 56)),  # 1
    (71.111, 12.222, None),
    (138.889, 5.833, (1.54814, 45.9)),
    (73.333, 24.444, None),
    (107.778, 23.611, (1.80411, 46.4)),  # 5
    (-116.667, 44.444, (1.50137, 56.5)),
    (432.031, 3.839, None),
    (INF, 18.383, None),  # 8: stop
    (-74.194, 12.222, (1.80411, 46.4)),
    (-52.778, 2.778, (1.7847, 26.1)),  # 10
    (515.056, 4.722, None),
    (-314.667, 11.111, (1.7725, 49.5)),
    (-87.5, 0.139, None),
    (-2777.778, 10.556, (1.7725, 49.5)),
    (-151.25, 0.139, None),  # 15
    (291.669, 9.444, (1.713, 53.9)),
    (-304.097, 106.44, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3576360A/embodiment-1")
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
