"""US11009676B2/example-5: telephoto lens, 11 elements, 48.515 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 48.515 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (196.68312, 8.0, (1.84666, 23.78)),  # 1
    (231.7474, 10.114, None),
    (36.79526, 3.406, (1.6516, 58.55)),
    (96.97495, 0.1, None),
    (21.26741, 6.059, (1.618, 63.33)),  # 5
    (-74.5929, 0.81, (1.53172, 48.84)),
    (14.04541, 6.28, None),
    (INF, 7.135, None),  # 8: stop
    (-16.73696, 0.87, (1.56732, 42.82)),
    (26.82531, 10.0, (1.618, 63.33)),  # 10
    (-26.02106, 0.2, None),
    (-548.42711, 3.021, (1.6516, 58.55)),
    (-55.25956, 0.2, None),
    (491.0826, 10.0, (1.6516, 58.55)),
    (-119.7611, 3.219, None),  # 15
    (-131.93625, 5.395, (1.59551, 39.24)),
    (27.2336, 7.0, (1.83481, 42.72)),
    (-56.44266, 5.227, None),
    (-34.56818, 1.0, (1.69895, 30.13)),
    (2777777.7778, 5.0, None),  # 20
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 6.328, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11009676B2/example-5")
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
