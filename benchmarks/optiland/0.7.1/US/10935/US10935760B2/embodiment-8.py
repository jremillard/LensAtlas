"""US10935760B2/embodiment-8: miniature camera lens, 7 elements, 4.44 mm, f/1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.44 / 1.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.331, None),  # 1: stop
    (2.365, 0.555, (1.544, 55.9)),
    (4.132, 0.149, None),
    (-13.972, 0.245, (1.65, 21.5)),
    (-10.207, 0.02, None),  # 5
    (3.791, 0.556, (1.544, 55.9)),
    (-26.772, 0.05, None),
    (-106.221, 0.3, (1.65, 21.5)),
    (4.059, 0.282, None),
    (5.165, 0.35, (1.639, 23.5)),  # 10
    (5.122, 0.438, None),
    (7.656, 1.2, (1.544, 55.9)),
    (-1.406, 0.29, None),
    (-3.636, 0.45, (1.544, 55.9)),
    (1.532, 0.6, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.267, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.16141, -1.7641e-02, 1.0944e-03, -6.7837e-03, 6.4382e-03, -2.4068e-03, -8.6683e-07, -3.2431e-06),
    3: (0.05848, -7.6299e-02, 5.2233e-03, 4.9781e-03, 2.3533e-03, -2.3831e-03, -1.6407e-05, -1.0857e-05),
    4: (19.477, -2.1971e-02, 1.7945e-04, 9.4123e-03, -3.6133e-03, 0.0, 0.0, 0.0),
    5: (20.0, -6.0478e-03, 1.2778e-03, 7.0496e-04, -2.6266e-04, 0.0, 0.0, 0.0),
    6: (-30.003, -1.44e-02, -1.0421e-01, 1.151e-01, -7.7166e-02, 4.1654e-02, -1.616e-02, 2.6355e-03),
    7: (-8.8733, -1.1903e-01, 6.9031e-02, 1.5879e-02, -5.7571e-02, 3.4978e-02, -9.8851e-03, 1.1373e-03),
    8: (-50.0, -1.0964e-02, 5.5972e-02, -3.3604e-02, -1.7803e-02, 1.6615e-02, -3.5288e-03, 1.8177e-04),
    9: (2.2111, 4.2613e-02, -6.4623e-03, -2.6807e-02, 1.5837e-02, -3.0447e-03, -1.1805e-05, 6.1978e-05),
    10: (6.6873, -1.0364e-01, 1.0931e-01, -1.1589e-01, 9.1632e-02, -4.1401e-02, 9.7191e-03, -9.4578e-04),
    11: (4.9263, -9.4835e-02, 3.9827e-02, -3.0208e-03, -1.7035e-02, 1.4675e-02, -4.5306e-03, 4.7776e-04),
    12: (8.2493, -9.9054e-03, 1.6058e-02, -1.587e-02, 8.7742e-03, -3.1684e-03, 6.2848e-04, -5.2774e-05),
    13: (-4.3211, 5.18e-02, -3.0749e-02, 1.5811e-02, -4.6013e-03, 7.2986e-04, -5.9472e-05, 1.9066e-06),
    14: (-1.3032, 4.5562e-02, -4.9161e-02, 1.6154e-02, -2.1013e-03, 8.6797e-05, 3.3464e-06, -2.6495e-07),
    15: (-7.343, -2.4644e-02, 5.7955e-03, -2.1502e-03, 5.3922e-04, -7.6488e-05, 5.3771e-06, -1.4471e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935760B2/embodiment-8")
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
