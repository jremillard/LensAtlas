"""US11971523B2/example-2: miniature camera lens, 8 elements, 4.32 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.235, None),  # 1: stop
    (2.2971, 0.4199, (1.54, 55.9)),
    (6.7647, 0.3685, None),
    (9.2947, 0.2, (1.7, 30.3)),
    (2.4053, 0.0716, None),  # 5
    (3.4572, 0.7674, (1.62, 60.3)),
    (-1.972, 0.1408, None),
    (-4.6149, 0.2, (1.61, 61.2)),
    (13.8715, 0.2615, None),
    (-116.455, 0.0914, (1.7, 30.3)),  # 10
    (8.3628, 0.1, None),
    (3.7834, 0.4383, (1.75, 44.9)),
    (14.4539, 0.5086, None),
    (21.9456, 0.2818, (1.54, 55.9)),
    (15.5073, 0.3759, None),  # 15
    (-3.265, 0.9696, (1.72, 29.6)),
    (8.023, 0.1247, None),
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0473, -5.17e-03, 2.0345e-02, -8.368e-02, 1.8164e-01, -2.1552e-01, 1.2073e-01, -2.99e-03, -2.744e-02, 8.586e-03),
    3: (0.5671, -4.78e-03, -4.938e-02, 2.4513e-01, -7.5542e-01, 1.4227e+00, -1.6722e+00, 1.1947e+00, -4.7551e-01, 8.0602e-02),
    4: (10.9671, -1.5864e-01, 1.035e-01, -2.9611e-01, 7.2077e-01, -1.2301e+00, 1.3479e+00, -9.0017e-01, 3.3101e-01, -5.093e-02),
    5: (-0.211, -1.4684e-01, 1.4828e-01, -3.1908e-01, 5.9049e-01, -8.1256e-01, 7.5264e-01, -4.3013e-01, 1.3517e-01, -1.771e-02),
    6: (0.1464, -3.442e-02, 5.7848e-02, -1.6788e-01, 3.077e-01, -4.0268e-01, 3.5545e-01, -1.9236e-01, 5.7004e-02, -7.14e-03),
    7: (-0.0961, -6.29e-03, 7.2539e-02, -1.9214e-01, 2.9721e-01, -2.7957e-01, 1.6039e-01, -5.26e-02, 8.831e-03, -6.7e-04),
    8: (0.3447, 2.1716e-02, 2.1654e-01, -6.8355e-01, 1.1805e+00, -1.2682e+00, 8.7517e-01, -3.768e-01, 9.1746e-02, -9.62e-03),
    9: (9.3417, -1.127e-02, 1.487e-01, -4.2525e-01, 5.9556e-01, -4.8603e-01, 2.3858e-01, -6.751e-02, 9.995e-03, -6.9e-04),
    10: (80.0, -1.478e-02, -2.2387e-01, 8.9051e-01, -1.9647e+00, 2.5817e+00, -2.052e+00, 9.6501e-01, -2.4621e-01, 2.612e-02),
    11: (24.187, -4.762e-02, -2.967e-01, 1.1199e+00, -2.2231e+00, 2.6966e+00, -2.0192e+00, 9.0862e-01, -2.2532e-01, 2.3695e-02),
    12: (-0.0545, -8.279e-02, -4.867e-02, 2.046e-01, -3.2672e-01, 2.9785e-01, -1.6034e-01, 4.8768e-02, -7.35e-03, 3.78e-04),
    13: (-17.7837, -7.094e-02, 2.3311e-02, -3.333e-02, 5.7878e-02, -7.344e-02, 5.5807e-02, -2.43e-02, 5.598e-03, -5.3e-04),
    14: (-80.0, -1.223e-01, -3.936e-02, 1.8863e-02, -9.02e-03, 3.7841e-02, -5.624e-02, 3.751e-02, -1.202e-02, 1.509e-03),
    15: (-80.0, -1.145e-02, -5.627e-02, 3.708e-02, 2.245e-03, -1.785e-02, 1.1245e-02, -3.34e-03, 4.92e-04, -2.9e-05),
    16: (0.5148, 2.682e-02, -1.574e-02, 1.5206e-02, -1.304e-02, 6.928e-03, -2.88e-03, 8.84e-04, -1.6e-04, 1.27e-05),
    17: (-9.3479, -1.065e-02, -6.78e-03, 5.683e-03, -2.34e-03, 5.88e-04, -9.5e-05, 9.55e-06, -5.4e-07, 1.33e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11971523B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
