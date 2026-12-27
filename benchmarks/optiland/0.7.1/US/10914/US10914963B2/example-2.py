"""US10914963B2/example-2: telephoto lens, 20 elements, 88.2 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 88.2 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (129.999, 5.04, (1.8515, 40.78)),  # 1
    (-125.302, 0.25, None),
    (46.296, 5.33, (1.497, 81.54)),
    (-12942.696, 1.14, None),
    (-129.685, 1.8, (1.85478, 24.8)),  # 5
    (136.518, 0.15, None),
    (47.626, 4.21, (1.497, 81.54)),
    (-788.051, 4.53, None),
    (-461.447, 1.5, (1.6968, 55.53)),
    (28.426, 2.63, None),  # 10
    (-136.62, 1.3, (1.72047, 34.71)),
    (21.767, 0.01, (1.56384, 60.67)),
    (21.767, 3.41, (1.92286, 20.88)),
    (56.668, 19.8, None),
    (INF, 1.8, None),  # 15: stop
    (-134.534, 2.32, (1.48749, 70.23)),
    (-54.371, 20.8, None),
    (64.396, 3.94, (1.6968, 55.53)),
    (-66.582, 0.15, None),
    (66.457, 4.49, (1.618, 63.4)),  # 20
    (-38.948, 0.01, (1.56384, 60.67)),
    (-38.948, 1.3, (1.85478, 24.8)),
    (-322.116, 6.04, None),
    (-93.94, 1.2, (1.72825, 28.46)),
    (112.723, 3.66, None),  # 25
    (127.2, 3.67, (1.8081, 22.76)),
    (-36.159, 0.01, (1.56384, 60.67)),
    (-36.159, 1.2, (1.65412, 39.68)),
    (23.342, 4.19, None),
    (-33.775, 1.2, (1.65412, 39.68)),  # 30
    (2035.478, 2.5, None),
    (63.492, 5.5, (1.618, 63.4)),
    (-74.154, 1.7, None),
    (71.428, 5.09, (1.72047, 34.71)),
    (-108.627, 28.17, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10914963B2/example-2")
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
