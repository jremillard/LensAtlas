"""US9261678B2/example-5: camera lens, 14 elements, 1 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 1 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.26679, 0.4222, (1.7725, 49.6)),  # 1
    (10.230017, 0.0167, None),
    (2.427674, 0.0833, (1.618, 63.33)),
    (1.219412, 0.4488, None),
    (2.804126, 0.0833, (1.80809, 22.76)),  # 5
    (1.113167, 0.5405, None),
    (5.301905, 0.0833, (1.497, 81.54)),
    (1.448442, 0.7905, None),
    (21.620563, 0.5555, (1.8061, 40.92)),
    (-0.986576, 0.1444, (1.72825, 28.46)),  # 10
    (-9.626014, 0.3005, None),
    (-239.036909, 0.0944, (1.8061, 40.92)),
    (1.595095, 0.4, (1.84666, 23.78)),
    (-4.443908, 0.3055, None),
    (INF, 0.2255, None),  # 15: stop
    (1.303008, 0.3055, (1.48749, 70.23)),
    (1.523723, 0.4449, None),
    (3.472078, 0.0833, (1.80518, 25.42)),
    (1.147274, 0.4055, (1.497, 81.54)),
    (-3.773128, 0.0167, None),  # 20
    (-7.35023, 0.3833, (1.497, 81.54)),
    (-1.09914, 0.0833, (1.80518, 25.42)),
    (-2.543342, 0.0167, None),
    (3.670545, 0.3833, (1.56883, 56.36)),
    (-3.818854, 1.3887, None),  # 25
    (INF, 0.1278, (1.5168, 64.2)),
    (INF, 0.3202, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261678B2/example-5")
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
