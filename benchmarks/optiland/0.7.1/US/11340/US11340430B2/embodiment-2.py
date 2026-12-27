"""US11340430B2/embodiment-2: miniature camera lens, 9 elements, 6.73 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.73 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.063, 0.402, (1.686, 18.4)),  # 1
    (31.171, 0.939, None),
    (INF, -0.889, None),  # 3: stop
    (2.61, 1.145, (1.544, 56)),
    (13.052, 0.057, None),  # 5
    (11.632, 0.3, (1.669, 19.5)),
    (5.665, 0.369, None),
    (INF, 0.132, None),
    (17.822, 0.324, (1.686, 18.4)),
    (13.515, 0.111, None),  # 10
    (-21.027, 0.553, (1.544, 56)),
    (-13.866, -0.184, None),
    (INF, 0.263, None),
    (24.35, 0.486, (1.544, 56)),
    (343.512, 0.631, None),  # 15
    (10.761, 0.525, (1.566, 37.4)),
    (6.499, 0.241, None),
    (2.918, 0.566, (1.544, 56)),
    (6.049, 0.903, None),
    (-12.001, 0.663, (1.534, 55.9)),  # 20
    (4.276, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.233, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.2853e-04, -2.0426e-04, 3.3835e-05, -5.2654e-06, 3.1313e-07, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 7.9731e-04, -2.1767e-04, 3.3657e-05, -6.6067e-06, 4.9053e-07, 0.0, 0.0, 0.0, 0.0),
    4: (-0.56854, 2.8294e-03, 3.7305e-03, -3.3618e-03, 2.101e-03, -7.2817e-04, 1.3481e-04, -1.0708e-05, 0.0, 0.0),
    5: (-98.912, -1.6374e-02, 1.9113e-02, -8.3544e-03, 1.3383e-03, 1.9086e-04, -8.9688e-05, 7.5511e-06, 0.0, 0.0),
    6: (29.317, -2.7342e-02, 2.8532e-02, -1.4515e-02, 4.1124e-03, -5.2045e-04, 2.143e-05, 5.2132e-07, 0.0, 0.0),
    7: (8.4227, -1.3268e-02, 1.3692e-02, -9.2563e-03, 4.0087e-03, -1.0264e-03, 1.4729e-04, 0.0, 0.0, 0.0),
    9: (0.97302, -3.0466e-02, -2.5916e-03, 3.5771e-03, -3.561e-03, 2.0689e-03, -4.6011e-04, 2.9441e-05, 0.0, 0.0),
    10: (25.499, -1.1479e-02, -3.6334e-02, 5.3363e-02, -5.1619e-02, 2.9788e-02, -9.5772e-03, 1.6258e-03, -1.1559e-04, 0.0),
    11: (-33.794, 3.118e-02, -6.458e-02, 8.9593e-02, -8.4614e-02, 4.7694e-02, -1.5448e-02, 2.6818e-03, -1.9373e-04, 0.0),
    12: (35.64, 4.9191e-02, -9.4395e-02, 8.1175e-02, -3.8351e-02, 6.9345e-03, 1.6356e-03, -1.0845e-03, 2.0871e-04, -1.4446e-05),
    14: (-99.0, 3.2079e-02, -8.2039e-02, 5.8017e-02, -2.0884e-02, 1.4514e-03, 1.511e-03, -5.1651e-04, 6.6464e-05, -3.1367e-06),
    15: (-99.0, -3.4384e-03, -1.4274e-02, 3.7941e-03, 1.5266e-03, -1.6237e-03, 5.8732e-04, -1.048e-04, 9.1807e-06, -3.1548e-07),
    16: (9.2943, -1.3332e-02, 5.0372e-03, -6.3266e-03, 3.4717e-03, -1.2525e-03, 2.899e-04, -4.1139e-05, 3.2252e-06, -1.055e-07),
    17: (-53.014, -2.5696e-02, 7.5864e-03, -3.0138e-03, 8.1875e-04, -1.7883e-04, 2.9004e-05, -2.8961e-06, 1.5277e-07, -3.2345e-09),
    18: (-1.1729, -3.3909e-02, 2.8139e-03, -2.5176e-03, 1.2147e-03, -3.2496e-04, 4.9268e-05, -4.16e-06, 1.8286e-07, -3.2735e-09),
    19: (-17.515, 2.1587e-02, -1.8281e-02, 5.2094e-03, -9.3311e-04, 1.0622e-04, -7.4962e-06, 3.1209e-07, -6.7367e-09, 5.209e-11),
    20: (4.5409, -4.1903e-02, 4.29e-03, 3.4806e-04, -1.047e-04, 1.0102e-05, -5.4345e-07, 1.7435e-08, -3.1427e-10, 2.4666e-12),
    21: (-0.42995, -4.3037e-02, 6.8263e-03, -8.7168e-04, 8.2718e-05, -5.4237e-06, 2.2875e-07, -5.7501e-09, 7.6186e-11, -3.943e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14, 7: 16, 8: 18, 9: 20}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340430B2/embodiment-2")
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
