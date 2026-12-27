"""US9778446B2/example-4: wide-angle lens, 9 elements, 3.67 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.67 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.3048, 0.6, (1.806098, 40.92)),  # 1
    (7.7106, 2.8, None),
    (576.9723, 0.3, (1.882023, 37.22)),
    (6.4631, 1.201, None),
    (10.0568, 1.7, (1.95906, 17.47)),  # 5
    (31.9652, 15.681, None),
    (INF, 0.4, None),  # 7: stop
    (5.9856, 2.2, (1.7433, 49.33)),
    (36.0581, 0.1, None),
    (37.6079, 1.81, (1.592824, 68.63)),  # 10
    (-27.0306, 0.4, (1.72825, 28.46)),
    (5.9384, 1.124, None),
    (5.858, 1.655, (1.497103, 81.56)),
    (-26.2891, 0.834, None),
    (108.5764, 0.8, (1.820798, 42.71)),  # 15
    (16.769, 2.217, None),
    (40.8633, 1.7, (1.691002, 54.82)),
    (-12.5566, 5.518, None),
    (INF, 0.8, (1.516798, 64.2)),
    (INF, 0.50005, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 4.8799744e-04, 2.5110353e-05, 2.0697385e-05, -2.1429136e-05, 3.7940461e-06, -3.8051735e-08, -3.2595455e-09, -1.3217457e-08, 2.3367553e-09, -1.2292186e-10),
    4: (0.0, 4.8157555e-04, -4.8204751e-04, 1.3850209e-04, -9.3613867e-05, 1.6946569e-05, 1.0351187e-06, -6.0944155e-07, -5.7943464e-08, 3.3448197e-08, -2.930753e-09),
    8: (0.0, 0.0, -1.9033166e-04, 0.0, -9.0324463e-06, 0.0, 8.6724811e-07, 0.0, -3.35304e-08, 0.0, -1.623316e-09),
    13: (0.0, 0.0, -1.2692999e-04, 0.0, 9.7823565e-05, 0.0, -1.5340896e-05, 0.0, 2.5716684e-06, 0.0, -1.557291e-07),
    14: (0.0, 0.0, 1.3331035e-03, 0.0, 1.1370387e-04, 0.0, -1.1157298e-05, 0.0, 2.7039391e-06, 0.0, -1.8141152e-07),
    15: (0.0, 0.0, 6.142258e-04, 0.0, -2.6956282e-05, 0.0, -2.5835199e-07, 0.0, 9.947564e-08, 0.0, -4.832787e-09),
    16: (0.0, 0.0, 1.0483846e-03, 0.0, -3.5634155e-05, 0.0, 8.5031345e-07, 0.0, 2.6348966e-08, 0.0, -2.9592798e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9778446B2/example-4")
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
