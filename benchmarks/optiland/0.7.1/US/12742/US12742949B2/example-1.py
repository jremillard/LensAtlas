"""US12742949B2/example-1: 20-element 485 mm f/5.8 telephoto lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (128.6213, 8.5472, (1.497, 81.61)),
    (1855.0184, 0.2257, None),
    (82.1712, 9.8467, (1.437, 95.1)),
    (291.1918, 3.7, None),
    (86.2308, 2.5, (1.7725, 49.63)),
    (57.9504, 3.3543, None),
    (61.4411, 9.64, (1.437, 95.1)),
    (197.3978, 18.5622, None),
    (-333.8043, 2, (1.7725, 49.63)),
    (93.3984, 0.3617, None),
    (73.6505, 9.0058, (1.437, 95.1)),
    (-256.0975, 29.8177, None),
    (126.7983, 1.5, (1.7725, 49.63)),
    (32.4202, 6.7928, (1.56732, 42.84)),
    (614.677, 5.1467, None),
    (91.765, 2.6326, (1.6727, 32.17)),
    (5455.7778, 1.5, (1.7725, 49.63)),
    (49.7976, 28.9503, None),
    (INF, 14.3265, None),  # stop
    (115.6881, 3.1058, (1.6727, 32.17)),
    (-37.9788, 1, (1.59282, 68.62)),
    (70.0614, 2.1219, None),
    (-243.6318, 0.9, (1.883, 40.81)),
    (47.2089, 5.8618, None),
    (28.0943, 5.4009, (1.6896, 31.14)),
    (-1449.5194, 5.0141, None),
    (-357.0678, 1, (1.94594, 17.98)),
    (21.1709, 5.9068, (1.69895, 30.05)),
    (149.0456, 2.9324, None),
    (41.7292, 10.1981, (1.7552, 27.53)),
    (-22.5524, 1, (1.883, 40.81)),
    (31.9918, 7.5209, (1.77047, 29.74)),
    (-92.9755, 3.7907, None),
    (-34.1613, 1, (1.90043, 37.37)),
    (-86.9114, 37.168151, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12742949B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 19,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 485 / 5.8)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(D, is_primary=True)

out = {"f": value(lens.paraxial.f2())}
y, u = lens.paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
print(json.dumps(out))
