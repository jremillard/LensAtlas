"""US10310227B2/embodiment-6: miniature camera lens, 7 elements, 4.17 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.17 / 1.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1: stop
    (2.087, 0.668, (1.534, 55.9)),
    (7.491, 0.076, None),
    (2.291, 0.2, (1.671, 19.3)),
    (1.53, 0.102, None),  # 5
    (2.776, 0.564, (1.534, 55.9)),
    (13.899, 0.06, None),
    (INF, 0.271, None),
    (739.602, 0.2, (1.559, 40.4)),
    (13.667, 0.201, None),  # 10
    (85.531, 0.586, (1.534, 55.9)),
    (-25.706, 0.2, None),
    (3.037, 0.73, (1.534, 55.9)),
    (16.607, 0.585, None),
    (-9.197, 0.318, (1.534, 55.9)),  # 15
    (2.119, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.139, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.52123, 6.7501e-03, 3.8466e-03, -6.3514e-03, 6.4908e-03, -3.4514e-03, 9.5256e-04, -8.7889e-05, 0.0, 0.0),
    3: (-5.5111, -3.0211e-02, 1.2727e-01, -2.1244e-01, 2.0248e-01, -1.1131e-01, 3.3287e-02, -4.1665e-03, 0.0, 0.0),
    4: (-0.4, -1.8195e-01, 3.3178e-01, -4.9878e-01, 4.6362e-01, -2.5469e-01, 7.6548e-02, -9.7702e-03, 0.0, 0.0),
    5: (-0.6, -2.047e-01, 3.3073e-01, -4.2105e-01, 2.9918e-01, -9.8687e-02, 7.149e-03, 1.714e-03, 0.0, 0.0),
    6: (-5.5492, -6.6854e-03, 5.382e-02, 4.1072e-02, -1.9181e-01, 2.1894e-01, -1.0547e-01, 1.8945e-02, 0.0, 0.0),
    7: (-57.411, -2.4778e-02, 7.0201e-04, 1.5467e-02, -1.9584e-02, 1.0199e-02, -1.4796e-03, -2.14e-04, 0.0, 0.0),
    9: (-6.0793, -1.7342e-01, 1.7991e-02, -4.3519e-02, 1.3125e-01, -1.3975e-01, 7.3883e-02, -1.5389e-02, 0.0, 0.0),
    10: (-0.000071763, -1.4188e-01, -3.0183e-02, 4.4309e-02, 3.2749e-03, -6.3614e-03, -1.3962e-03, 1.3427e-03, 4.7351e-04, 0.0),
    11: (-46.232, -2.1015e-02, -2.9224e-02, -1.1476e-02, -5.0416e-02, 1.8155e-01, -2.3872e-01, 1.6046e-01, -5.6255e-02, 8.0341e-03),
    12: (-10.807, -1.378e-01, 1.3369e-01, -1.9136e-01, 1.885e-01, -1.3292e-01, 6.4713e-02, -2.161e-02, 4.5813e-03, -4.8235e-04),
    13: (-36.614, 1.3398e-02, -1.4464e-01, 2.0567e-01, -2.4699e-01, 2.0499e-01, -1.1107e-01, 3.7223e-02, -7.0397e-03, 5.7791e-04),
    14: (-5.511, -1.1324e-02, -4.1586e-03, -3.2995e-02, 2.5862e-02, -9.8116e-03, 1.4895e-03, 1.4898e-04, -6.8028e-05, 5.1332e-06),
    15: (-89.979, -3.0902e-01, 3.3468e-01, -3.1558e-01, 1.9497e-01, -8.2045e-02, 2.3861e-02, -4.4893e-03, 4.8117e-04, -2.2093e-05),
    16: (-19.379, -1.0372e-01, 9.2664e-02, -6.1913e-02, 2.5352e-02, -6.4034e-03, 1.0147e-03, -9.9114e-05, 5.4834e-06, -1.3182e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310227B2/embodiment-6")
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
