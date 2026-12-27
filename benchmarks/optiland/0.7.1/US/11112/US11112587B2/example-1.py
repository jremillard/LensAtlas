"""US11112587B2/example-1: wide-angle lens, 19 elements, -1 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27
EPD = -1 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.9824, 0.5912, (1.58313, 59.46)),  # 1
    (4.2802, 2.0112, None),
    (11.3341, 0.4223, (1.83481, 42.72)),
    (2.0637, 1.8461, None),
    (-2.3698, 1.6063, (1.83481, 42.72)),  # 5
    (-3.4655, 0.005, None),
    (4.67, 0.8559, (1.7725, 49.6)),
    (-25.2694, 0.7514, None),
    (-3.7273, 1.2782, (1.8061, 33.27)),
    (-4.1602, 1.3117, None),  # 10
    (7.5741, 1.4296, (1.59282, 68.62)),
    (-2.7352, 0.1828, (1.71736, 29.52)),
    (-73.2107, 1.3385, None),
    (7.865, 1.6911, (1.497, 81.61)),
    (-2.8675, 0.2051, (1.80518, 25.46)),  # 15
    (-42.3621, 1.8543, None),
    (6.4852, 1.3101, (1.58313, 59.46)),
    (-4.8774, 1.0238, None),
    (3.9852, 0.7768, (1.84666, 23.78)),
    (6.2029, 3.2834, None),  # 20
    (-3.0932, 1.0135, (1.51742, 52.43)),
    (12.9587, 0.3367, None),
    (-346.6075, 1.3162, (1.8, 29.84)),
    (-4.7977, 4.2562, None),
    (7.7867, 1.0402, (1.59282, 68.62)),  # 25
    (-11.6091, 3.83, None),
    (INF, 0.4856, None),  # 27: stop
    (2.6531, 0.1534, (1.51742, 52.43)),
    (2.2689, 1.021, None),
    (-2.2729, 0.1454, (1.84666, 23.78)),  # 30
    (10.1197, 0.7284, (1.59282, 68.62)),
    (-3.8164, 0.0051, None),
    (45.4997, 0.8863, (1.59282, 68.62)),
    (-3.6908, 2.3577, None),
    (12.0795, 0.8812, (1.89286, 20.36)),  # 35
    (-15.0017, 3.0406, None),
    (INF, 4.223, (1.51633, 64.14)),
    (INF, 0.003, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-1.322710352, 2.77841807e-02, 2.85276272e-04, -1.03627997e-03, 1.08380363e-04, 1.62391178e-05, -3.01306781e-06, 1.84123627e-08, 3.91729924e-08, -3.75509981e-09, -1.82713607e-10, 3.0035722e-11, -2.54501112e-12, 1.1064634e-12, 1.15328327e-13),
    2: (-6.12420208, 4.78947876e-02, -2.608668e-02, 3.33058901e-02, -2.57078731e-02, 1.42004634e-02, -5.56679848e-03, 1.57318981e-03, -3.26527884e-04, 4.96148861e-05, -5.48184635e-06, 4.27780457e-07, -2.38316223e-08, 2.96299823e-10, -2.06984108e-10),
    17: (-0.854333308, -4.10191592e-03, 8.80229915e-03, -6.87678586e-03, 3.65219363e-03, -4.01407946e-03, 2.63264761e-03, -8.32233769e-04, 6.89229504e-05, 1.78029344e-05, 5.19477138e-06, -5.4037143e-06, 1.25757478e-06, -1.11289734e-07, 2.06167105e-09),
    18: (-15.9999945, -1.22975751e-02, 1.47531149e-02, -3.26414061e-03, -2.33907692e-03, 1.26837185e-03, -3.92634934e-04, 1.25241685e-04, -2.49278838e-05, 4.39416157e-07, 5.36948473e-08, 2.52132806e-07, -7.98650726e-08, 8.69366896e-09, -5.41667909e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11112587B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
