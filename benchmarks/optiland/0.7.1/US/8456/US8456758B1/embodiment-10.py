"""US8456758B1/embodiment-10: miniature camera lens, 5 elements, 2.98 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.98 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.23136, 0.468, (1.543, 56.5)),  # 1
    (-9.7422, 0.014, None),
    (INF, 0.076, None),  # 3: stop
    (-2.55924, 0.23, (1.64, 23.3)),
    (9.4534, 0.178, None),  # 5
    (2.52423, 0.245, (1.614, 25.6)),
    (2.78774, 0.211, None),
    (89.2857, 0.713, (1.544, 55.9)),
    (-1.00958, 0.318, None),
    (-1.44763, 0.28, (1.544, 55.9)),  # 10
    (1.83679, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.177, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.67605, 4.34742e-01, -6.1791e-01, 2.57107e-01, 1.64841e-01, -5.19247e-01, -3.31397e-01),
    2: (-39.4233, -1.88741e-02, -7.25105e-02, -3.94765e-01, 1.30743e+00, -3.04363e+00, 2.22909e+00),
    4: (-46.6803, 8.27492e-02, 5.3571e-01, -4.8744e-01, -2.92923e+00, 7.91998e+00, -4.23424e+00),
    5: (-50.0, 2.40187e-01, 2.16984e-01, 3.98168e-01, -2.0908e+00, 2.84704e+00, 5.61992e-01),
    6: (-32.0915, -4.01465e-01, -5.45704e-02, 1.42087e-02, 7.31722e-01, 3.66418e-01, 0.0),
    7: (-29.9407, -2.82143e-01, -2.05511e-01, 3.54853e-01, -7.51677e-02, 3.45534e-01, 0.0),
    8: (-50.0, 3.41736e-02, 1.64702e-01, -8.38759e-01, 1.45471e+00, -1.12455e+00, 3.21212e-01),
    9: (-4.73699, -1.21789e-01, 3.63698e-01, -4.4482e-01, 3.16763e-01, -1.22883e-01, 8.96277e-03),
    10: (-4.58074, -1.44216e-01, -6.0078e-02, 4.09543e-02, -4.25106e-03, -5.37366e-04, 1.40382e-04),
    11: (-17.2104, -1.13158e-01, 4.86159e-02, -2.13113e-02, 6.89815e-03, -1.47422e-03, 1.97952e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-10")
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
