"""US11009676B2/example-2: camera lens, 9 elements, 36.019 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 36.019 / 1.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.68409, 2.659, (1.83481, 42.72)),  # 1
    (96.72661, 0.2, None),
    (18.60318, 5.183, (1.618, 63.33)),
    (-53.1114, 0.81, (1.54072, 47.23)),
    (12.03665, 4.547, None),  # 5
    (INF, 5.353, None),  # 6: stop
    (-14.25088, 1.62, (1.61293, 37)),
    (19.92789, 8.0, (1.618, 63.33)),
    (-22.47644, 0.2, None),
    (203.35067, 3.511, (1.83481, 42.72)),  # 10
    (-41.27145, 2.79, None),
    (-17.81903, 4.662, (1.84666, 23.78)),
    (-20.44061, 0.1, None),
    (52.53768, 5.57, (1.618, 63.33)),
    (-42.34645, 6.07, None),  # 15
    (-30.22328, 1.0, (1.7552, 27.51)),
    (2525252.52525, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 6.231, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11009676B2/example-2")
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
