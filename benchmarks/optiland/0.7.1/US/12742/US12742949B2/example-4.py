"""US12742949B2/example-4: telephoto lens, 19 elements, 494.99 mm, f/5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 494.99 / 5.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (152.6407, 5.9639, (1.497, 81.61)),  # 1
    (479.5683, 6.9529, None),
    (80.8597, 11.9755, (1.437, 95.1)),
    (585.1357, 6.0275, None),
    (72.6166, 2.5, (1.6968, 55.46)),  # 5
    (58.8047, 31.4706, None),
    (68.7654, 11.2371, (1.437, 95.1)),
    (-142.8542, 2.0, (1.7725, 49.63)),
    (77.6483, 5.8849, None),
    (50.6036, 7.7034, (1.437, 95.1)),  # 10
    (255.1568, 23.4115, None),
    (169.1233, 1.4, (1.883, 40.81)),
    (31.9189, 7.9145, (1.62004, 36.3)),
    (-406.6786, 5.1657, None),
    (131.6201, 0.9, (1.497, 81.61)),  # 15
    (45.7614, 26.7072, None),
    (INF, 10.6662, None),  # 17: stop
    (77.1288, 3.0224, (1.77047, 29.74)),
    (-69.5028, 0.9, (1.59282, 68.62)),
    (47.7243, 4.0951, None),  # 20
    (-266.3337, 0.9, (1.883, 40.81)),
    (50.7912, 5.5666, None),
    (28.3565, 6.1268, (1.6727, 32.17)),
    (-106.0047, 5.8834, None),
    (-62.5186, 1.0, (1.94594, 17.98)),  # 25
    (21.1671, 5.8948, (1.6727, 32.17)),
    (-301.0473, 0.2, None),
    (48.3691, 8.618, (1.80809, 22.76)),
    (-22.949, 1.0, (1.883, 40.81)),
    (43.1894, 4.9693, (1.7552, 27.53)),  # 30
    (674.8222, 17.5497, None),
    (-34.211, 1.0, (1.90043, 37.37)),
    (-54.5225, 36.741297, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12742949B2/example-4")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
