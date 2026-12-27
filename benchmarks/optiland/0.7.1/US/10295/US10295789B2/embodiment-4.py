"""US10295789B2/embodiment-4: miniature camera lens, 4 elements, 5.41 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.41 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.393, None),  # 1
    (INF, -0.393, None),  # 2: stop
    (1.642, 0.99, (1.535, 55.6)),
    (-10.494, 0.032, None),
    (35.985, 0.449, (1.636, 24)),  # 5
    (2.326, 1.579, None),
    (-15.095, 0.544, (1.636, 24)),
    (-3.79, 0.412, None),
    (-2.338, 0.274, (1.535, 55.6)),
    (-100.0, 0.429, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.386, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.4753, 3.8498e-02, 3.9001e-03, -3.428e-03, 2.242e-03, 8.8556e-04, -1.3559e-03),
    4: (-1.9876, 1.2495e-03, 9.3998e-03, -1.2301e-02, 3.42e-03, -2.4382e-03, -1.9904e-04),
    5: (475.22, -1.4565e-02, 2.1774e-02, -1.0482e-02, -3.0434e-04, -1.6784e-04, -1.2267e-04),
    6: (0.43163, 1.9595e-02, 1.5518e-02, 4.4677e-02, -3.6029e-02, 1.9718e-02, 7.0109e-03),
    7: (26.03, -6.0824e-02, 2.6529e-02, -7.6174e-02, 4.9254e-02, -2.0233e-02, 2.39e-03),
    8: (4.1352, -2.9009e-02, 4.6982e-02, -8.4083e-02, 5.2498e-02, -1.6421e-02, 2.0394e-03),
    9: (0.44459, -3.7602e-02, 4.8448e-02, -5.8492e-02, 3.8441e-02, -1.121e-02, 1.1971e-03),
    10: (-500.0, -5.0638e-02, -2.1227e-03, 6.9737e-03, -2.4901e-03, 3.3475e-04, -2.034e-05),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295789B2/embodiment-4")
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
