"""US9235027B2/embodiment-6: miniature camera lens, 6 elements, 3.86 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.86 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.786, 0.499, (1.56, 57)),  # 1
    (21.216, 0.009, None),
    (INF, 0.09, None),  # 3: stop
    (2.719, 0.28, (1.632, 23.4)),
    (1.569, 0.502, None),  # 5
    (12.304, 0.401, (1.56, 57)),
    (-4.308, 0.314, None),
    (-0.842, 0.327, (1.65, 21.4)),
    (-1.23, 0.05, None),
    (1.492, 0.51, (1.56, 57)),  # 10
    (3.595, 0.603, None),
    (-2.324, 0.27, (1.535, 55.7)),
    (-46.512, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.399, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.44463, -8.522e-03, 1.3833e-02, -6.093e-02, 3.168e-02, -1.4446e-02, 8.9264e-03, -2.0306e-02),
    2: (3.0, -1.1749e-01, 2.2125e-01, -3.6011e-01, 2.6815e-01, -6.7746e-02, -1.8497e-02, -3.2149e-02),
    4: (-21.932, -6.7382e-02, 2.1399e-01, -2.5385e-01, 1.5051e-01, -3.1339e-02, 1.1359e-02, -3.2557e-02),
    5: (-2.8741, -3.8831e-02, 1.7208e-01, -6.5711e-02, -4.2613e-02, 2.3429e-02, 8.1485e-03, 1.1659e-02),
    6: (-1.0, -8.9937e-02, 9.1695e-03, -9.3073e-02, 9.5551e-02, -5.208e-02, 4.8054e-02, -1.5481e-02),
    7: (7.9947, -5.6506e-02, 6.2745e-02, -2.0823e-01, 3.1716e-01, -3.2139e-01, 1.9622e-01, -4.6517e-02),
    8: (-3.4629, 1.0068e-02, 3.1911e-02, 9.783e-03, -6.1362e-03, 5.0711e-05, -3.8271e-04, 6.3394e-05),
    9: (-0.94138, 9.311e-02, -1.3558e-02, 2.5804e-02, -6.2181e-03, -5.2191e-04, 5.5247e-05, 0.0),
    10: (-10.54, 4.5391e-02, -1.7218e-01, 1.5202e-01, -8.1977e-02, 2.4866e-02, -3.7251e-03, 2.1166e-04),
    11: (-10.0, 3.9906e-02, -1.4285e-01, 1.0778e-01, -4.693e-02, 1.2467e-02, -1.8654e-03, 1.1884e-04),
    12: (0.042855, 1.7763e-03, -7.8263e-02, 7.6942e-02, -2.822e-02, 5.2179e-03, -4.7957e-04, 1.7329e-05),
    13: (-1.0, -6.8571e-02, -1.4854e-02, 3.1813e-02, -1.4826e-02, 3.2606e-03, -3.4298e-04, 1.3653e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235027B2/embodiment-6")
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
