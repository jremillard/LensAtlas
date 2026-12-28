"""US3874771A/example-5: camera lens, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.88904, 0.101821, (1.717, 47.99)),  # 1
    (5.77321, 0.001177, None),
    (0.43607, 0.097113, (1.78831, 47.37)),
    (0.68124, 0.031782, None),
    (0.94172, 0.023739, (1.68893, 31.17)),  # 5
    (0.30648, 0.1427, None),
    (INF, 0.142753, None),  # 7: stop
    (-0.34637, 0.022954, (1.7283, 28.68)),
    (7.48043, 0.102998, (1.78831, 47.37)),
    (-0.60714, 0.005689, None),  # 10
    (-1.74852, 0.087696, (1.78831, 47.37)),
    (-0.565, 0.00255, None),
    (3.29359, 0.056698, (1.744, 44.77)),
    (-2.61616, 0.70993, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3874771A/example-5")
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
