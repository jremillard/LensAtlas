"""US12197039B2/embodiment-6: miniature camera lens, 8 elements, 7.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.3 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.7437, None),  # 1: stop
    (2.7926, 0.8333, (1.547, 56.1)),
    (8.131, 0.03, None),
    (6.619, 0.23, (1.68, 20.4)),
    (4.3036, 0.2968, None),  # 5
    (7.9863, 0.4181, (1.547, 56.1)),
    (13.195, 0.4603, None),
    (-24.1488, 0.5222, (1.571, 37.3)),
    (-10.4406, 0.1734, None),
    (54.9779, 0.2601, (1.68, 20.4)),  # 10
    (13.1111, 0.566, None),
    (160.3333, 0.5609, (1.571, 37.3)),
    (-13.3566, 0.8925, None),
    (6.7255, 0.796, (1.547, 56.1)),
    (29.5026, 1.1039, None),  # 15
    (-3.7226, 0.526, (1.537, 55.7)),
    (11.9577, 0.1288, None),
    (INF, 0.2546, (1.517, 64.2)),
    (INF, 0.5592, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -2.9143e-04, 1.5492e-03, -1.0518e-03, 3.2379e-04, -4.1436e-05, -2.0475e-06, 5.6314e-07, -5.4701e-08, 0.0),
    3: (0.0, 6.114e-03, -1.1906e-02, 7.4855e-03, -2.0742e-03, 2.3848e-04, -6.6078e-06, 0.0, 0.0, 0.0),
    4: (0.0, 6.9966e-03, -1.0599e-02, 5.8057e-03, -4.0848e-04, -4.4984e-04, 1.2302e-04, -8.6869e-06, 0.0, 0.0),
    5: (0.0, 6.249e-03, -1.8569e-03, 3.991e-04, 1.4416e-03, -8.7017e-04, 2.1446e-04, -2.1525e-05, 0.0, 0.0),
    6: (14.3534, -3.6308e-03, 1.1858e-03, -3.8794e-03, 5.832e-03, -4.7516e-03, 2.4432e-03, -7.4863e-04, 1.2664e-04, -9.1622e-06),
    7: (1.2321, -1.0662e-03, -2.8702e-03, 4.2268e-03, -4.0095e-03, 2.6528e-03, -1.1226e-03, 3.257e-04, -5.925e-05, 5.3475e-06),
    8: (0.0, -7.7452e-03, -8.8926e-03, 4.1664e-03, -2.2199e-03, 1.4609e-05, 5.7167e-04, -3.1252e-04, 7.4742e-05, -7.1127e-06),
    9: (0.0, 8.2814e-04, -2.2585e-02, 2.37e-02, -2.0623e-02, 1.2143e-02, -4.7589e-03, 1.1841e-03, -1.678e-04, 1.025e-05),
    10: (0.0, -1.4818e-02, -1.1349e-02, 1.2141e-02, -6.494e-03, 2.1401e-03, -4.6808e-04, 7.0658e-05, -6.9445e-06, 3.2297e-07),
    11: (0.0, -2.0712e-02, -1.3059e-03, 2.738e-03, -8.8385e-04, 6.6655e-05, 2.4121e-05, -6.4563e-06, 5.9135e-07, -1.8789e-08),
    12: (0.0, -7.1343e-03, -9.7331e-04, -5.8341e-04, 5.1226e-04, -2.5442e-04, 7.6256e-05, 1.328e-05, 1.2127e-06, -4.4189e-08),
    13: (0.0, -1.0071e-02, 3.525e-05, 3.5775e-04, -2.2876e-04, 6.3261e-05, -8.8038e-06, 6.7452e-07, -2.7878e-08, 5.0019e-10),
    14: (-0.6456, -1.093e-02, -4.2299e-04, -9.9484e-05, 3.5788e-05, -3.2567e-06, 6.4766e-08, 7.2515e-09, -4.5249e-10, 7.6078e-12),
    15: (0.0, 1.5579e-03, -1.7769e-03, -1.6192e-05, 5.0093e-05, -7.4077e-06, 5.4047e-07, -2.2175e-08, 4.8901e-10, -4.5106e-12),
    16: (-1.3251, 1.184e-03, -1.6992e-03, 3.5092e-04, -3.1191e-05, 1.5678e-06, -4.8048e-08, 8.9465e-10, -9.3376e-12, 4.1995e-14),
    17: (0.0, -5.2041e-03, -2.8764e-04, 1.1029e-04, -1.1987e-05, 6.9334e-07, -2.3772e-08, 4.8455e-10, -5.4134e-12, 2.5448e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12197039B2/embodiment-6")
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
