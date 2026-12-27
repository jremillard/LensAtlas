"""US10031317B2/embodiment-11: miniature camera lens, 3 elements, 4.77 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.77 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.718, 0.745, (1.583, 55)),  # 1
    (-5.727, 0.04, None),
    (INF, 0.049, None),  # 3: stop
    (-8.074, 1.051, (1.614, 25.6)),
    (2.64, 0.939, None),  # 5
    (-12.018, 1.3, (1.64, 23.3)),
    (28.152, 0.316, None),
    (INF, 0.35, (1.517, 64.2)),
    (INF, 0.294, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.99182, 1.1161e-02, 1.4481e-02, -3.5796e-02, 3.1107e-02, -1.5102e-02, 0.0),
    2: (-1.0, 1.6958e-02, 3.4567e-03, -2.948e-02, 1.6853e-02, -5.1448e-03, 0.0),
    4: (-35.109, 1.8094e-02, 1.6889e-02, -2.1314e-02, -9.1958e-04, 1.3445e-02, 0.0),
    5: (-87.354, 5.585e-01, -1.898e+00, 5.5586e+00, -9.8481e+00, 9.4766e+00, -3.6977e+00),
    6: (-55.959, -6.934e-02, -8.7244e-02, 1.3929e-01, -1.3841e-01, 4.0025e-02, 5.9606e-03),
    7: (-90.0, -2.8689e-02, -3.1955e-02, 2.411e-02, -1.0521e-02, 2.1689e-03, -1.578e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031317B2/embodiment-11")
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
