"""US7184221B2/example-6: camera lens, 24 elements, 28.8 mm, f/3.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 28.8 / 3.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (119.245, 3.0, (1.834, 37.2)),  # 1
    (69.427, 8.31, (1.496999, 81.6)),
    (2874.028, 0.15, None),
    (81.906, 6.94, (1.496999, 81.6)),
    (1860.891, 1.8, None),  # 5
    (197.63, 1.9, (1.772499, 49.6)),
    (22.885, 6.75, None),
    (-142.776, 1.6, (1.834807, 42.7)),
    (48.995, 0.15, None),
    (36.01, 4.52, (1.698947, 30.1)),  # 10
    (-364.028, 2.34, None),
    (-38.722, 1.4, (1.834807, 42.7)),
    (63.605, 3.4, (1.84666, 23.9)),
    (-115.913, 43.28, None),
    (INF, 1.4, None),  # 15: stop
    (151.712, 1.5, (1.805181, 25.4)),
    (49.354, 4.73, (1.48749, 70.2)),
    (-58.993, 0.15, None),
    (86.284, 2.99, (1.48749, 70.2)),
    (-132.595, 0.15, None),  # 20
    (46.167, 3.35, (1.572501, 57.7)),
    (-923.062, 1.9, None),
    (-145.199, 1.5, (1.651597, 58.5)),
    (143.348, 1.71, None),
    (-68.339, 1.5, (1.622992, 58.2)),  # 25
    (30.247, 3.6, (1.805181, 25.4)),
    (147.328, 15.72, None),
    (281.611, 1.5, (1.84666, 23.9)),
    (35.008, 6.33, (1.48749, 70.2)),
    (-42.191, 0.15, None),  # 30
    (122.418, 3.25, (1.517417, 52.4)),
    (-104.441, 0.15, None),
    (38.319, 6.6, (1.496999, 81.5)),
    (-45.455, 1.5, (1.806098, 41)),
    (-109.278, 1.1, None),  # 35
    (116.121, 1.5, (1.834807, 42.7)),
    (20.308, 0.54, None),
    (21.236, 9.37, (1.620041, 36.3)),
    (-29.161, 0.15, None),
    (-31.343, 1.8, (1.712995, 53.9)),  # 40
    (31.521, 6.06, None),
    (201.994, 4.0, (1.48749, 70.2)),
    (-248.556, 38.970635, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7184221B2/example-6")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
