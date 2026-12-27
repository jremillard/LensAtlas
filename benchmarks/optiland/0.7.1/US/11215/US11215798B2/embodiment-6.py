"""US11215798B2/embodiment-6: miniature camera lens, 6 elements, 3.67 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 2
EPD = 3.67 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.11, None),  # 1
    (INF, -0.1, None),  # 2: stop
    (2.077, 0.882, (1.545, 56.1)),
    (-3.248, 0.068, None),
    (INF, -0.036, None),  # 5
    (-10.043, 0.21, (1.669, 19.5)),
    (4.603, 0.23, None),
    (2.432, 0.235, (1.584, 28.2)),
    (2.268, 0.39, None),
    (-2.616, 0.332, (1.669, 19.5)),  # 10
    (-2.963, 0.032, None),
    (1.426, 0.366, (1.544, 56)),
    (2.14, 0.549, None),
    (3.428, 0.34, (1.534, 55.9)),
    (1.307, 0.4, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-8.1564, 4.6804e-02, 1.1788e-01, -1.3316e+00, 4.4482e+00, -8.1313e+00, 7.6364e+00, -2.8954e+00, 0.0, 0.0),
    4: (-99.0, 1.6874e-01, -1.3618e+00, 1.4934e+00, 2.3464e+00, -7.4345e+00, 6.9179e+00, -2.2786e+00, 0.0, 0.0),
    6: (-88.922, 7.4019e-01, -2.3959e+00, 4.0362e+00, -3.2965e+00, 1.0637e+00, 2.1623e-02, 0.0, 0.0, 0.0),
    7: (7.5624, 2.2713e-01, -1.2723e-03, -1.0774e+00, 2.5331e+00, -2.4108e+00, 8.7741e-01, 0.0, 0.0, 0.0),
    8: (-1.5157, -2.9032e-01, -3.1681e-02, 8.7968e-01, -1.8801e+00, 1.7945e+00, -6.5939e-01, 0.0, 0.0, 0.0),
    9: (-4.1931, -1.304e-01, -3.7235e-01, 1.1992e+00, -1.8751e+00, 1.592e+00, -6.7849e-01, 1.1961e-01, 0.0, 0.0),
    10: (-1.6522, 5.5095e-01, -8.8537e-01, 6.0388e-01, 1.7888e-01, -6.9275e-01, 4.3297e-01, -8.3693e-02, 0.0, 0.0),
    11: (-4.7054, 4.3211e-01, -8.7255e-01, 9.8081e-01, -6.162e-01, 1.4737e-01, 2.5897e-02, -1.7314e-02, 1.8907e-03, 0.0),
    12: (-0.95631, -5.3205e-02, -2.8624e-01, 4.9075e-01, -5.7298e-01, 4.469e-01, -2.252e-01, 6.8983e-02, -1.1462e-02, 7.8257e-04),
    13: (-24.426, 1.6569e-01, -2.9993e-01, 2.5254e-01, -1.6438e-01, 7.9295e-02, -2.5171e-02, 4.7966e-03, -4.8843e-04, 2.0062e-05),
    14: (0.45968, -4.3845e-01, 2.3808e-01, -9.6969e-02, 5.1229e-02, -2.4346e-02, 7.3133e-03, -1.2742e-03, 1.1873e-04, -4.5954e-06),
    15: (-1.1723, -4.7783e-01, 3.8213e-01, -2.4748e-01, 1.1696e-01, -3.7041e-02, 7.4859e-03, -9.205e-04, 6.2608e-05, -1.8031e-06),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11215798B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
