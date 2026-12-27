"""US11579412B2/embodiment-2: miniature camera lens, 8 elements, 8.51 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.51 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.86, None),  # 1: stop
    (2.96, 0.954, (1.544, 56)),
    (15.85, 0.084, None),
    (59.615, 0.33, (1.607, 26.6)),
    (6.616, 0.322, None),  # 5
    (11.357, 0.61, (1.544, 56)),
    (-100.0, 0.059, None),
    (INF, 0.487, None),
    (-15.224, 0.36, (1.634, 23.8)),
    (-73.937, 0.325, None),  # 10
    (48.96, 0.749, (1.551, 48)),
    (-49.247, 0.707, None),
    (51.529, 0.659, (1.566, 37.4)),
    (-109.393, 0.459, None),
    (5.821, 0.97, (1.607, 26.6)),  # 15
    (5.36, 0.932, None),
    (-5.013, 0.74, (1.544, 56)),
    (-99.65, 0.257, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.473, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.21207, -8.7259e-04, 1.0047e-03, -1.002e-03, 4.5934e-04, -1.2421e-04, 1.7943e-05, -1.2628e-06, 0.0, 0.0),
    3: (-90.0, 2.8109e-03, 3.9159e-03, -4.0959e-03, 1.9709e-03, -4.4965e-04, 4.9048e-05, -2.1432e-06, 0.0, 0.0),
    4: (0.0, 2.1682e-03, 4.539e-03, -3.2603e-03, 1.3385e-03, -2.3829e-04, 1.5001e-05, 0.0, 0.0, 0.0),
    5: (0.0, 4.0024e-03, -4.2167e-06, 2.3495e-03, -1.4973e-03, 4.9047e-04, -5.9774e-05, 0.0, 0.0, 0.0),
    6: (-37.794, -3.1564e-03, 2.9629e-03, -4.4226e-03, 5.7077e-03, -4.0698e-03, 1.7789e-03, -4.5466e-04, 6.2713e-05, -3.5983e-06),
    7: (0.0, -7.3961e-03, -2.5717e-03, 5.1615e-03, -4.6812e-03, 2.4675e-03, -7.1879e-04, 1.0713e-04, -6.0677e-06, 0.0),
    9: (0.0, -2.4591e-02, -1.7884e-04, -1.3276e-03, 1.7811e-03, -1.6658e-03, 9.3563e-04, -3.0824e-04, 5.3795e-05, -3.8777e-06),
    10: (0.0, -2.2168e-02, 5.0642e-03, -9.2983e-03, 9.7469e-03, -6.0531e-03, 2.2643e-03, -4.9996e-04, 5.9752e-05, -2.9548e-06),
    11: (82.025, -8.0586e-03, -3.7192e-03, 3.4976e-03, -1.667e-03, 4.2032e-04, -5.4886e-05, 2.2858e-06, 1.9245e-07, -1.6035e-08),
    12: (0.0, -9.1311e-03, -4.7752e-03, 3.934e-03, -1.7371e-03, 4.7313e-04, -8.1852e-05, 8.6558e-06, -5.0525e-07, 1.2416e-08),
    13: (0.0, -7.6822e-03, -5.2578e-04, -4.7806e-05, -1.0894e-04, 4.6349e-05, -7.4265e-06, 5.4258e-07, -1.4928e-08, 0.0),
    14: (0.0, -2.7241e-02, 1.3092e-02, -4.3296e-03, 8.006e-04, -8.5989e-05, 5.5554e-06, -2.1353e-07, 4.503e-09, -4.0096e-11),
    15: (-0.30991, -5.2472e-02, 1.4805e-02, -3.1255e-03, 3.8281e-04, -2.5992e-05, 9.0985e-07, -1.0812e-08, -1.9548e-10, 4.9124e-12),
    16: (0.0, -3.7193e-02, 7.6914e-03, -1.3904e-03, 1.624e-04, -1.1981e-05, 5.6481e-07, -1.6652e-08, 2.8101e-10, -2.0765e-12),
    17: (-1.0, -5.6693e-03, -1.5915e-03, 5.3065e-04, -6.2007e-05, 4.0163e-06, -1.5738e-07, 3.7174e-09, -4.8823e-11, 2.7423e-13),
    18: (0.0, 3.3892e-04, -1.659e-03, 3.3192e-04, -3.2272e-05, 1.8351e-06, -6.4296e-08, 1.3642e-09, -1.6005e-11, 7.9305e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11579412B2/embodiment-2")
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
