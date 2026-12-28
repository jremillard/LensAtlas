"""US11016281B2/table-1: microscope system, 12 elements, NA 0.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 12.56
OBJECT_DISTANCE = 156.927

ROWS = [  # radius, thickness, index
    (-40.6619, 3.03, 1.64825),  # 1
    (50.71, 6.024, 1.83932),
    (-84.3099, 0.697, None),
    (102.8477, 3.474, 1.81077),
    (37.5679, 7.732, 1.48915),  # 5
    (-68.7541, 119.0, None),
    (14.0427, 3.57, 1.49846),
    (-185.9612, 0.301, None),
    (18.1858, 3.897, 1.43986),
    (-20.4365, 1.561, 1.48915),  # 10
    (20.1257, 0.471, None),
    (8.5226, 2.977, 1.43986),
    (-36.266, 2.523, 1.75844),
    (5.7177, 2.746, None),
    (-7.3477, 1.733, 1.51825),  # 15
    (10.1728, 3.09, 1.43986),
    (-9.8755, 8.021, None),
    (22.1977, 3.268, 1.51825),
    (-20.4097, 13.244, None),
    (INF, 0.17, 1.52626),  # 20
    (INF, 0.01322, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11016281B2/table-1")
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


lens = build(ROWS, OBJECT_DISTANCE)
out = {}
out["m"] = abs(value(lens.paraxial.magnification()))
print(json.dumps(out))
