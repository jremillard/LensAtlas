"""US9201213B2/example-4: telephoto lens, 11 elements, 1 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.4157367, 0.02247, (1.58144, 40.75)),  # 1
    (0.571664, 0.13749, None),
    (0.771643, 0.08987, (1.8061, 33.27)),
    (104.4543287, 0.05616, None),
    (0.5854917, 0.17537, (1.51633, 64.14)),  # 5
    (-3.0301381, 0.06903, None),
    (-4.2381338, 0.03331, (1.6668, 33.05)),
    (0.368551, 0.14027, None),
    (-0.4211433, 0.02247, (1.51633, 64.14)),
    (0.4023844, 0.13294, (1.497, 81.54)),  # 10
    (-0.4395653, 0.02247, None),
    (INF, 0.1647, None),  # 12: stop
    (0.5622059, 0.0674, (1.497, 81.54)),
    (-3.1912739, 0.02808, None),
    (0.70966, 0.11233, (1.58913, 61.14)),  # 15
    (-0.5024245, 0.01685, (1.71736, 29.52)),
    (0.4414187, 0.16336, None),
    (0.9280947, 0.11789, (1.80518, 25.42)),
    (-0.6419706, 0.10331, None),
    (-0.4755105, 0.01685, (1.51742, 52.43)),  # 20
    (2.0737815, 0.05616, None),
    (INF, 0.02584, (1.51632, 64)),
    (INF, 0.22499, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201213B2/example-4")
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
