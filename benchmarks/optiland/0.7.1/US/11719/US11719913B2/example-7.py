"""US11719913B2/example-7: miniature camera lens, 7 elements, 5.63 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.63 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.2411, 0.5064, (1.546, 56.11)),  # 1
    (3.0, 0.01, None),
    (3.0, 0.6, (1.546, 56.11)),
    (12.4218, 0.1406, None),
    (INF, -0.0883, None),  # 5: stop
    (7.0273, 0.3916, (1.666, 20.4)),
    (3.7239, 0.4038, None),
    (39.5456, 0.5196, (1.546, 56.11)),
    (42.9753, 0.2305, None),
    (24.0, 0.45, (1.666, 20.4)),  # 10
    (25.0, 0.4, None),
    (-42.156, 1.0, (1.546, 56.11)),
    (-1.8187, 0.34, None),
    (-5.3853, 0.5, (1.536, 55.74)),
    (2.0925, 0.2436, None),  # 15
    (INF, 0.4276, (1.517, 64.2)),
    (INF, 0.7788, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0101, 1.2424e-04, -3.4286e-03, 1.1412e-02, -1.9551e-02, 1.9366e-02, -1.1679e-02, 4.2053e-03, -8.3349e-04, 6.9466e-05),
    4: (-20.1644, -7.94e-02, 1.1596e-01, -8.8341e-02, 1.2976e-02, 4.3295e-02, -4.6334e-02, 2.2527e-02, -5.5836e-03, 5.7044e-04),
    6: (-5.2189, -9.1058e-02, 1.2699e-01, -9.1315e-02, 7.7471e-03, 5.9578e-02, -6.5823e-02, 3.4817e-02, -9.5456e-03, 1.0912e-03),
    7: (-0.7002, -2.6983e-02, 1.9308e-02, 4.79e-02, -1.457e-01, 2.0685e-01, -1.8182e-01, 1.0238e-01, -3.4384e-02, 5.2925e-03),
    8: (1.7261, -3.7405e-02, 1.0099e-02, 1.616e-03, -1.0979e-01, 2.7881e-01, -3.5955e-01, 2.5908e-01, -9.9668e-02, 1.6028e-02),
    9: (2.0653, -4.7487e-02, 4.3494e-03, 2.3907e-02, -7.2394e-02, 8.636e-02, -6.2407e-02, 2.827e-02, -7.4033e-03, 8.697e-04),
    10: (98.3956, -8.3706e-02, 5.4778e-03, 3.2938e-02, -5.6108e-02, 4.8074e-02, -2.8177e-02, 1.1398e-02, -2.6923e-03, 2.6761e-04),
    11: (-28.1672, -7.353e-02, 9.725e-03, -3.1779e-04, 8.4417e-03, -1.2687e-02, 7.8228e-03, -2.3898e-03, 3.5988e-04, -2.1409e-05),
    12: (-99.0, -1.7722e-02, -4.1819e-03, -1.3568e-02, 2.0485e-02, -1.2999e-02, 4.6341e-03, -9.7279e-04, 1.1253e-04, -5.5133e-06),
    13: (-8.8336, -7.9708e-02, 7.2229e-02, -5.5225e-02, 2.8007e-02, -8.6695e-03, 1.643e-03, -1.873e-04, 1.183e-05, -3.1868e-07),
    14: (-2.0233, -5.9233e-02, 8.5921e-03, 2.136e-03, -7.145e-04, 8.0373e-05, -3.6032e-06, -3.4963e-08, 8.8298e-09, -2.2679e-10),
    15: (-9.9656, -4.7624e-02, 1.5101e-02, -3.6488e-03, 5.9989e-04, -6.598e-05, 4.6305e-06, -1.9144e-07, 4.0651e-09, -3.164e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11719913B2/example-7")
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
