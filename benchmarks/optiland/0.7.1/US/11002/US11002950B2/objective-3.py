"""US11002950B2/objective-3: microscope objective, 15 elements, 45 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 36

ROWS = [  # radius, thickness, index
    (50.0023, 6.2995, 1.75504),  # 1
    (-294.7101, 2.0, 1.63779),
    (33.833, 1.9344, None),
    (47.6049, 3.9049, 1.75504),
    (228.7538, 2.0, 1.63779),  # 5
    (94.7933, 0.1, None),
    (49.9894, 16.6885, 1.73806),
    (-77.2046, 7.1061, 1.61344),
    (20.7265, 4.8884, None),
    (-32.3362, 12.0, 1.43876),  # 10
    (-20.616, 0.8, 1.63779),
    (38.5172, 10.4675, 1.43876),
    (-46.0232, 0.1, None),
    (62.1359, 12.8018, 1.63779),
    (66.4218, 13.4741, 1.43876),  # 15
    (-44.818, 0.1, None),
    (55.2747, 4.0, 1.51635),
    (25.3911, 15.7484, 1.43876),
    (-90.581, 0.1, None),
    (42.3993, 7.0, 1.60303),  # 20
    (144.2477, 0.1, None),
    (41.033, 18.2948, 1.75504),
    (21.4448, 9.9046, None),
    (INF, 0.187, 1.52103),
    (INF, 0.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11002950B2/objective-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
