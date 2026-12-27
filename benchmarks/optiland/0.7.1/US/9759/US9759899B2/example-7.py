"""US9759899B2/example-7: camera lens, 17 elements, 8.201 mm, f/1.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 8.201 / 1.26

ROWS = [  # radius, thickness, (index, Abbe number)
    (63.3211, 1.6, (2.001, 25.46)),  # 1
    (43.98071, 8.5108, (1.595, 67.73)),
    (-389.31854, 0.01, None),
    (41.66598, 5.4731, (1.497, 81.61)),
    (127.23023, 0.862, None),  # 5
    (INF, 0.8, (2.001, 29.13)),
    (16.75969, 4.0819, None),
    (-60.61502, 0.81, (1.613, 44.27)),
    (19.35559, 3.9124, (2.104, 17.02)),
    (767.72616, 0.9366, None),  # 10
    (-55.57829, 0.7501, (2.104, 17.02)),
    (-250.01682, 32.467, None),
    (-24.80621, 0.7598, (1.541, 47.2)),
    (49.01706, 1.4963, (2.003, 19.32)),
    (103.04484, 6.068, None),  # 15
    (-95.30152, 3.0036, (1.9, 37.37)),
    (-23.1018, 1.0, None),
    (INF, 2.5, None),  # 18: stop
    (25.00011, 2.7793, (1.497, 81.61)),
    (89.6048, 0.1, None),  # 20
    (19.09114, 5.0002, (1.538, 74.7)),
    (-64.85477, 0.9693, None),
    (-25.70044, 1.0, (1.923, 18.9)),
    (116.22974, 7.5, None),
    (-103.00875, 2.9518, (2.003, 19.32)),  # 25
    (-22.96866, 0.1, None),
    (INF, 1.0, (1.752, 25.05)),
    (13.88894, 2.5, None),
    (42.31783, 2.4998, (1.697, 55.53)),
    (-42.31783, 0.1, None),  # 30
    (18.25064, 2.4895, (1.497, 81.61)),
    (INF, 0.0, None),
    (INF, 4.0, (1.516, 64.05)),
    (INF, 10.02611, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9759899B2/example-7")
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
