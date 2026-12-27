"""US10295785B2/embodiment-3: miniature camera lens, 7 elements, 6.343 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.343 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.463, None),  # 1: stop
    (5.943297362, 0.471, (1.565, 58)),
    (12.05981882, 0.757, None),
    (-16.00200166, 0.921, (1.565, 58)),
    (-7.872563245, 0.05, None),  # 5
    (5.511420453, 0.221, (1.661, 20.4)),
    (4.033391685, 0.499, None),
    (11.39500644, 1.574, (1.565, 58)),
    (-29.04385254, 0.797, None),
    (-3.902515824, 1.995, (1.565, 58)),  # 10
    (-2.845464083, 0.05, None),
    (-7.731776354, 0.602, (1.565, 58)),
    (-4.286482856, 0.05, None),
    (2.998926125, 1.193, (1.661, 20.4)),
    (1.691880531, 0.5, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 1.977, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.558329, -2.19928e-03, -1.113683e-04, 1.210637e-05, -3.86013e-06),
    3: (20.7009, -2.790054e-03, -7.378107e-05, 1.946572e-05, -6.731351e-06),
    4: (3.275456, -6.426245e-03, -9.149353e-04, 2.335226e-04, -3.780642e-05),
    5: (-6.81728, -1.106666e-02, 2.415431e-05, 5.047735e-05, -1.32894e-05),
    6: (-32.0495, -4.122849e-03, -9.09037e-04, 7.747361e-05, -1.17386e-05),
    7: (-15.15061, -5.334425e-04, -5.455424e-04, 2.004404e-05, -8.276344e-07),
    8: (-50.0, -3.653394e-03, 2.960608e-04, -1.439689e-05, -1.233331e-06),
    9: (49.33667, -3.045463e-03, -8.096466e-05, 1.139941e-05, -7.211685e-07),
    10: (-4.47697, -7.20899e-03, 1.360152e-04, 2.834872e-05, -8.896623e-07),
    11: (-0.841821, 1.461343e-03, -8.637607e-05, -5.897483e-06, 6.255476e-07),
    12: (-50.0, 2.331796e-03, -1.472024e-04, -7.166122e-07, 8.614646e-08),
    13: (-15.90009, 1.080285e-03, -6.108133e-05, -2.250728e-06, 1.126373e-07),
    14: (-3.854211, -3.301153e-03, -1.3093e-05, 7.858497e-07, 8.267504e-09),
    15: (-2.855491, -2.768878e-03, 6.891661e-05, -8.741562e-07, 2.278791e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295785B2/embodiment-3")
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
