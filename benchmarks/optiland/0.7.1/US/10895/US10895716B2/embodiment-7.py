"""US10895716B2/embodiment-7: miniature camera lens, 6 elements, 5.18 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.18 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.451, None),  # 1: stop
    (1.476, 0.632, (1.545, 56.1)),
    (20.275, 0.04, None),
    (6.43, 0.231, (1.642, 22.5)),
    (2.446, 0.276, None),  # 5
    (INF, 0.123, None),
    (10.11, 0.317, (1.639, 23.2)),
    (4.922, 0.36, None),
    (9.129, 0.261, (1.68, 18.4)),
    (30.477, 1.024, None),  # 10
    (5.564, 0.356, (1.582, 30.2)),
    (2.013, 0.145, None),
    (4.528, 0.375, (1.68, 18.4)),
    (6.583, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.54, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.17615, 1.1286e-02, -7.6441e-04, 1.1217e-02, -4.3238e-03, 0.0, 0.0, 0.0),
    3: (-3.2483, -1.1831e-02, 1.6459e-01, -2.3971e-01, 1.2666e-01, -1.8124e-02, 0.0, 0.0),
    4: (10.14, -9.6618e-02, 3.1755e-01, -4.017e-01, 2.1826e-01, -3.3827e-02, 0.0, 0.0),
    5: (0.046172, -9.0562e-02, 2.6718e-01, -2.1163e-01, 1.1329e-01, 0.0, 0.0, 0.0),
    7: (-72.295, -8.6761e-02, 2.8973e-01, -1.9923e-01, 1.449e-01, -6.258e-02, 0.0, 0.0),
    8: (-40.47, -1.1196e-01, 3.3512e-01, -2.7606e-01, 2.2854e-01, -6.4024e-02, 0.0, 0.0),
    9: (16.989, -3.3402e-01, 1.1363e-01, -6.0374e-02, 3.1992e-02, 0.0, 0.0, 0.0),
    10: (-16.951, -2.4904e-01, 9.5368e-02, -2.6518e-02, 9.3918e-03, 5.3256e-03, 0.0, 0.0),
    11: (-56.524, -1.2199e-01, -5.6251e-02, 7.8653e-02, -3.2789e-02, 5.9264e-03, -1.1909e-04, -6.1145e-05),
    12: (-0.039787, -1.5932e-01, 9.8281e-03, 1.5364e-02, -1.3562e-02, 5.4422e-03, -1.1035e-03, 8.6775e-05),
    13: (-2.1318, -1.2267e-01, 7.7689e-02, -5.4822e-02, 2.4245e-02, -5.7805e-03, 7.0466e-04, -3.5284e-05),
    14: (0.73598, -1.3734e-01, 5.8684e-02, -1.7128e-02, 2.419e-03, 2.2129e-04, -1.0387e-04, 8.0614e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10895716B2/embodiment-7")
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
