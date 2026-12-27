"""US11061207B2/example-1: camera lens, 18 elements, 88.78 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 88.78 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (105.5121, 6.07, (2.00272, 19.32)),  # 1
    (366.2734, 0.15, None),
    (56.9581, 5.02, (1.497, 81.54)),
    (85.1608, 3.01, None),
    (139.1324, 2.0, (1.62588, 35.7)),  # 5
    (48.2057, 7.3, None),
    (300.1002, 4.42, (1.8707, 40.73)),
    (-178.4202, 1.7, (1.89286, 20.36)),
    (83.8883, 0.85, None),
    (89.1431, 3.8, (1.90366, 31.31)),  # 10
    (215.0735, 4.0, None),
    (INF, 19.85, None),  # 12: stop
    (64.5283, 4.35, (2.00272, 19.32)),
    (157.7263, 0.15, None),
    (68.5197, 8.61, (1.497, 81.54)),  # 15
    (-108.3719, 1.58, (1.74077, 27.79)),
    (50.0387, 11.61, None),
    (-36.5058, 2.47, (1.80518, 25.42)),
    (172.0887, 9.78, (1.6516, 58.55)),
    (-57.2894, 0.15, None),  # 20
    (-222.3325, 4.93, (1.95906, 17.47)),
    (-72.2361, 0.15, None),
    (127.8942, 9.67, (1.497, 81.54)),
    (-84.2783, 1.75, None),
    (72.5446, 8.68, (1.816, 46.62)),  # 25
    (-381.6845, 0.1, None),
    (736.9216, 1.85, (1.673, 38.26)),
    (61.353, 3.99, (2.001, 29.13)),
    (112.7966, 0.56, None),
    (120.9918, 1.66, (1.69895, 30.13)),  # 30
    (43.6313, 6.35, None),
    (172.7774, 2.0, (1.80139, 45.45)),
    (86.4861, 33.29, None),
    (INF, 3.3, (1.5168, 64.2)),
    (INF, 1.0, None),  # 35
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    32: (0.0, -3.0390996e-06, 8.5559839e-09, -8.9853874e-10, 5.0779792e-12, 5.6600127e-13, 8.0666908e-15, -1.6466657e-16, -9.2023746e-18, -4.8010897e-20, 1.2851357e-20, 7.8463379e-22, 2.475632e-23, 2.2035968e-25, -2.7237162e-26, -1.9786792e-27, -6.2035578e-29, 1.3918273e-30),
    33: (0.0, -5.6923108e-07, -4.7171599e-08, 2.0893634e-09, 8.6887734e-12, -6.8621242e-13, -1.038668e-14, 3.7514096e-16, 2.5176536e-17, 7.2652834e-19, 7.6996358e-21, -3.1223701e-22, -1.6889951e-23, -1.6232796e-25, 2.342608e-26, 1.4923925e-27, 1.1108692e-29, -5.9644862e-30),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11061207B2/example-1")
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
