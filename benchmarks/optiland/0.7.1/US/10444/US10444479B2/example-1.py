"""US10444479B2/example-1: camera lens, 23 elements, 17.5 mm, f/2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26
EPD = 17.5 / 2.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.61541, 2.3, (1.91082, 35.25)),  # 1
    (33.564, 14.241, None),
    (-201.16388, 2.2, (1.91082, 35.25)),
    (83.56609, 13.942, None),
    (66.02817, 4.001, (1.89286, 20.36)),  # 5
    (111.80779, 5.602, None),
    (6242.39464, 5.501, (1.49905, 81.2)),
    (-111.12186, 6.951, None),
    (223.47999, 2.201, (1.71271, 29.49)),
    (41.84117, 13.12, (1.51009, 80.28)),  # 10
    (-90.92667, 0.12, None),
    (79.47859, 4.563, (1.79501, 48.84)),
    (-1359.26065, 1.016, None),
    (120.22965, 3.201, (1.54062, 75.66)),
    (-224.71075, 1.011, None),  # 15
    (62.29998, 1.2, (1.90557, 37.44)),
    (27.32275, 6.578, None),
    (-44.44453, 1.2, (1.43875, 94.66)),
    (32.09475, 1.969, None),
    (33.98298, 5.61, (1.5927, 35.31)),  # 20
    (-47.06984, 1.051, (1.59282, 68.62)),
    (-648.86171, 18.669, None),
    (-28.53792, 1.051, (1.59282, 68.62)),
    (118.86777, 2.11, (1.5927, 35.31)),
    (-171.82898, 21.186, None),  # 25
    (INF, 2.002, None),  # 26: stop
    (132.72242, 3.001, (1.84667, 23.83)),
    (-95.06119, 0.281, None),
    (33.33355, 7.711, (1.497, 81.54)),
    (-31.54574, 1.1, (1.9536, 32.33)),  # 30
    (992.70252, 8.959, None),
    (113.15719, 4.201, (1.76358, 34.78)),
    (-50.42003, 1.0, None),
    (43.86121, 1.112, (1.95214, 32.49)),
    (18.65089, 5.822, (1.73743, 54.31)),  # 35
    (121.45114, 0.343, None),
    (37.38582, 11.684, (1.43875, 94.66)),
    (-24.7063, 1.731, (2.001, 29.13)),
    (24.53164, 11.188, None),
    (36.16766, 6.48, (1.51138, 64.37)),  # 40
    (-62.86268, 0.0, None),
    (INF, 2.3, (1.51633, 64.14)),
    (INF, 20.266, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10444479B2/example-1")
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
