"""US9201215B2/embodiment-7: miniature camera lens, 5 elements, 3.81 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.81 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.318, None),  # 1: stop
    (1.348, 0.591, (1.544, 55.9)),
    (16.992, 0.01, None),
    (INF, 0.025, None),
    (-58.506, 0.24, (1.64, 23.3)),  # 5
    (4.368, 0.419, None),
    (-7.691, 0.337, (1.64, 23.3)),
    (-7.372, 0.491, None),
    (-6.677, 0.317, (1.64, 23.3)),
    (-17.432, 0.1, None),  # 10
    (1.725, 0.808, (1.544, 55.9)),
    (1.407, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1458, -2.6699e-02, 1.2577e-01, -4.0995e-01, 5.7007e-01, -3.5096e-01, 0.0, 0.0),
    3: (19.577, -9.9766e-02, -1.6081e-01, 1.1911e+00, -2.376e+00, 1.9792e+00, -6.2694e-01, 0.0),
    5: (20.0, -9.1607e-02, 6.3755e-02, 8.1036e-01, -1.9435e+00, 1.8179e+00, -5.6668e-01, 0.0),
    6: (-12.747, 4.0402e-02, 1.6819e-01, -1.1613e-01, 1.3454e-01, -1.164e-01, 2.7107e-01, 0.0),
    7: (-54.251, -1.2612e-01, -3.0836e-01, -7.7301e-02, 3.1938e+00, -8.8026e+00, 1.0096e+01, -4.1662e+00),
    8: (-35.253, -8.7208e-02, -6.6871e-02, -8.4036e-01, 3.0532e+00, -4.5465e+00, 3.2829e+00, -9.053e-01),
    9: (-58.791, 4.3062e-01, -8.3799e-01, 8.5912e-01, -6.3309e-01, 2.6665e-01, -5.4393e-02, 4.2686e-03),
    10: (-20.629, 2.0475e-01, -2.4607e-01, 1.3209e-01, -5.9001e-02, 2.0792e-02, -4.1529e-03, 3.216e-04),
    11: (-3.094, -3.7261e-01, 2.5381e-01, -1.0149e-01, 2.6093e-02, -4.1748e-03, 3.7728e-04, -1.4697e-05),
    12: (-4.0273, -1.7876e-01, 1.112e-01, -5.4684e-02, 1.7576e-02, -3.361e-03, 3.4246e-04, -1.4164e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201215B2/embodiment-7")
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
