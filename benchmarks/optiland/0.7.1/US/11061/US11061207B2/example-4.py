"""US11061207B2/example-4: camera lens, 18 elements, 90.69 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 90.69 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.3198, 6.31, (2.00272, 19.32)),  # 1
    (296.9315, 0.15, None),
    (56.9835, 5.0, (1.497, 81.54)),
    (81.6191, 3.0, None),
    (120.5885, 2.0, (1.6398, 34.47)),  # 5
    (47.0088, 7.3, None),
    (241.5805, 4.85, (1.8707, 40.73)),
    (-167.9267, 1.7, (1.89286, 20.36)),
    (81.3917, 1.01, None),
    (92.232, 3.8, (1.90366, 31.31)),  # 10
    (221.0199, 4.0, None),
    (INF, 19.52, None),  # 12: stop
    (60.5274, 4.63, (2.00272, 19.32)),
    (146.5635, 0.15, None),
    (75.2797, 7.92, (1.497, 81.54)),  # 15
    (-121.1586, 1.5, (1.74077, 27.79)),
    (48.2221, 11.89, None),
    (-36.3175, 2.16, (1.80809, 22.76)),
    (144.4083, 11.48, (1.65844, 50.88)),
    (-59.1899, 0.15, None),  # 20
    (-245.0172, 5.17, (1.95906, 17.47)),
    (-72.4984, 0.15, None),
    (115.0585, 9.67, (1.497, 81.54)),
    (-91.4347, 1.75, None),
    (76.0704, 8.34, (1.816, 46.62)),  # 25
    (-389.839, 0.1, None),
    (726.2021, 1.76, (1.673, 38.26)),
    (70.1373, 3.37, (2.001, 29.13)),
    (119.4884, 0.74, None),
    (112.5814, 1.67, (1.72047, 34.71)),  # 30
    (46.1672, 6.76, None),
    (184.695, 2.0, (1.80139, 45.45)),
    (87.2134, 33.37, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0, None),  # 35
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    32: (0.0, -2.8542387e-06, 1.1438446e-08, -7.897815e-10, 3.6695345e-12, 4.5431667e-13, 4.7979237e-15, -2.3827989e-16, -1.0951538e-17, -1.0260798e-19, 1.0991713e-20, 7.3915527e-22, 2.4943114e-23, 3.208652e-25, -2.0337501e-26, -1.6773109e-27, -5.4383756e-29, 1.2680289e-30),
    33: (0.0, -4.4946748e-07, -4.1638264e-08, 2.0418984e-09, 7.2150774e-12, -7.7607811e-13, -1.4904222e-14, 2.4260238e-16, 2.22352e-17, 6.9325533e-19, 8.4576603e-21, -2.626181e-22, -1.6291929e-23, -2.32114e-25, 1.8028026e-26, 1.3318048e-27, 1.7501173e-29, -4.644025e-30),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11061207B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
