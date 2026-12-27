"""US12730281B2/embodiment-3: camera lens, 4 elements, 13.49 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 13.49 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.43, None),  # 1: stop
    (7.8861, 1.166, (1.806, 40.7)),
    (-9.2633, 0.632, None),
    (-6.8379, 0.3, (1.544, 56)),
    (21.3657, 0.034, None),  # 5
    (15.824, 0.418, (1.639, 23.5)),
    (2.7707, 0.496, None),
    (7.7072, 0.643, (1.534, 56)),
    (-6.413, -0.327, None),
    (INF, 0.8, None),  # 10
    (INF, 13.28, (1.569, 56.1)),
    (INF, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.233, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.66386, -1.0315213e-03, 1.8890023e-04, 2.0831895e-05, -1.8061725e-05, 3.0749367e-06, -1.6706092e-07, 2.0288735e-10, 0.0, 0.0),
    3: (5.7277, -3.4007262e-03, 4.023933e-03, -1.2768161e-03, 2.3216628e-04, -2.4094318e-05, 1.3624971e-06, -3.4370831e-08, 0.0, 0.0),
    4: (0.0128251, -5.6507347e-02, 5.7706585e-02, -3.2225162e-02, 1.1369306e-02, -2.6380847e-03, 4.0470451e-04, -3.9819732e-05, 2.2897638e-06, -5.8706468e-08),
    5: (-69.1815, -1.3774657e-02, -2.5804281e-02, 3.1587667e-02, -1.6643073e-02, 4.8979812e-03, -8.4760479e-04, 8.4167425e-05, -4.2966727e-06, 8.1562235e-08),
    6: (0.0, -2.5088066e-02, -2.7548622e-02, 3.6207813e-02, -1.7940576e-02, 4.7782948e-03, -7.1261721e-04, 5.4338754e-05, -1.3685934e-06, -2.9767537e-08),
    7: (-8.01088, -5.5987107e-02, 4.0657248e-02, -1.9326595e-02, 7.7105789e-03, -2.5678979e-03, 6.237389e-04, -9.8212084e-05, 8.8410538e-06, -3.4425171e-07),
    8: (-44.2275, -2.2277829e-02, 1.1776364e-04, 5.5423071e-03, -4.4491114e-03, 1.8806442e-03, -4.9070297e-04, 7.8925301e-05, -6.975528e-06, 2.5394317e-07),
    9: (5.28709, 5.0164247e-04, -3.60357e-03, 4.466021e-03, -2.9027464e-03, 1.1442227e-03, -2.7990283e-04, 4.174968e-05, -3.3594421e-06, 1.0983395e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-3")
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
