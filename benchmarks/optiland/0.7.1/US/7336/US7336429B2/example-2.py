"""US7336429B2/example-2: camera lens, 16 elements, 55 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 55 / 4.12

ROWS = [  # radius, thickness, index
    (85.7087, 2.0, 1.84666),  # 1
    (57.5735, 5.5745, 1.49782),
    (-222.0109, 10.3, None),
    (63.6511, 3.839, 1.48749),
    (1451.7746, 2.4186, None),  # 5
    (-118.8637, 1.2, 1.772499),
    (33.5785, 3.2606, None),
    (-27.6308, 1.2, 1.772499),
    (27.4073, 3.5535, 1.84666),
    (-169.046, 18.99366, None),  # 10
    (INF, 1.4, None),  # 11: stop
    (120.6398, 3.2381, 1.595509),
    (-49.3276, 0.2, None),
    (66.106, 4.5917, 1.49782),
    (-28.9658, 1.2, 1.84666),  # 15
    (-67.2049, 0.2, None),
    (21.0635, 3.0894, 1.595509),
    (39.6345, 7.5924, None),
    (850.6075, 1.1, 1.84666),
    (34.7015, 3.3055, 1.48749),  # 20
    (-54.7399, 3.0, None),
    (139.2837, 2.643, 1.805181),
    (-32.2926, 1.1, 1.8044),
    (30.489, 7.6355, None),
    (32.0587, 3.2001, 1.595509),  # 25
    (-107.8477, 2.2346, None),
    (-18.0875, 1.1, 1.7725),
    (-35.7802, 40.829641, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7336429B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=IdealMaterial(glass) if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
