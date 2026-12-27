"""US10241298B1/embodiment-2: miniature camera lens, 7 elements, 3.877 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.877 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, None),  # 1: stop
    (-8.029, 0.23, (1.6613, 20.37)),
    (-16.821, 0.025, None),
    (2.079, 0.516, (1.5352, 56.09)),
    (-14.581, 0.467, None),  # 5
    (19.779, 0.22, (1.8211, 24.06)),
    (4.587, 0.1, None),
    (-41.842, 0.321, (1.8211, 24.06)),
    (-9.838, 0.59, None),
    (-1.959, 0.631, (1.5352, 56.09)),  # 10
    (-0.984, 0.03, None),
    (6.685, 0.651, (1.5352, 56.09)),
    (4.498, 0.05, None),
    (2.825, 0.32, (1.6713, 19.24)),
    (1.13, 0.665, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.0593e-03, 7.2783e-03, 2.4866e-03, -5.7239e-02, 4.1292e-02, -4.7737e-03, 0.0),
    3: (0.0, 4.7832e-02, -4.6955e-02, 1.4657e-02, -3.1178e-02, 3.3554e-03, 1.1544e-02, -1.5101e-03),
    4: (0.86665, 3.6867e-02, -7.9174e-02, 7.539e-02, -4.3965e-02, -9.5055e-03, 5.6463e-03, -5.0583e-03),
    5: (0.0, -4.8538e-02, 4.0067e-02, -1.2614e-02, 1.2626e-03, 5.774e-03, -1.3811e-02, -9.0488e-03),
    6: (0.0, -1.0027e-01, -4.5471e-02, 5.4385e-02, -3.3473e-03, 5.2902e-04, -2.8118e-03, -9.9546e-04),
    7: (0.0, -3.3614e-02, -2.0596e-03, 1.7568e-02, -6.8441e-03, -9.4414e-03, 1.1462e-03, 2.0476e-04),
    8: (0.0, -2.0307e-02, 5.6243e-02, 3.7733e-03, -2.1363e-02, 3.7083e-03, 1.6972e-05, 0.0),
    9: (0.0, -6.1644e-02, 3.2082e-02, -7.4347e-03, 1.2723e-02, 4.1937e-04, 0.0, 0.0),
    10: (-0.13118, 1.6869e-02, 1.3645e-02, -2.5697e-04, -8.0723e-04, -4.3614e-05, 0.0, 0.0),
    11: (-2.9022, -6.02e-02, 4.1794e-02, -3.9576e-03, -4.1503e-04, -1.1794e-04, 1.5888e-05, 0.0),
    12: (-4.7122, -7.5624e-03, -1.0084e-03, -4.9014e-05, 7.1048e-06, 0.0, 0.0, 0.0),
    13: (-0.8235, -1.4508e-02, -1.8965e-03, 1.9424e-04, -8.5812e-05, 6.5247e-06, 1.5943e-06, -2.2994e-07),
    14: (-3.4997, -4.0196e-02, 3.7182e-03, -2.2817e-04, 2.0983e-05, 2.7327e-06, -2.7035e-07, -4.8472e-08),
    15: (-5.1703, -2.7525e-02, 3.1769e-03, -3.2117e-05, -1.5975e-05, 5.2037e-07, 8.2812e-08, -1.33e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241298B1/embodiment-2")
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
