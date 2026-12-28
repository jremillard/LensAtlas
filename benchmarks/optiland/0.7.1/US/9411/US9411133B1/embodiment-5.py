"""US9411133B1/embodiment-5: miniature camera lens, 5 elements, 5.45 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.45 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.555, 0.691, (1.544, 55.9)),  # 1
    (-12.292, 0.03, None),
    (INF, 0.038, None),  # 3: stop
    (25.602, 0.453, (1.64, 23.3)),
    (2.303, 0.464, None),  # 5
    (10.423, 0.285, (1.64, 23.3)),
    (7.364, 0.697, None),
    (-2.296, 0.397, (1.64, 23.3)),
    (-3.045, 0.035, None),
    (1.143, 0.277, (1.53, 55.8)),  # 10
    (1.052, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.93, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.070607, -1.8074e-02, 4.5793e-02, -4.3725e-02, -3.9741e-02, 8.3236e-02, -3.9467e-02, 0.0),
    2: (-90.0, -4.4797e-02, 1.4916e-01, -8.3454e-02, -2.1656e-02, 3.9725e-02, -2.0521e-02, 0.0),
    4: (-90.0, -1.1297e-01, 2.0929e-01, 3.6529e-02, -2.5008e-01, 1.9812e-01, -5.3635e-02, 0.0),
    5: (-9.5894, -9.8813e-02, 2.0368e-01, -2.5154e-01, 5.8187e-01, -6.3252e-01, 2.7378e-01, 0.0),
    6: (-16.168, -3.312e-01, 5.6082e-01, -1.7866e+00, 4.9038e+00, -6.5868e+00, 4.2475e+00, -1.0962e+00),
    7: (9.1633, -1.6747e-01, 2.1723e-01, -1.4581e-01, 5.9995e-01, -6.3156e-01, 1.7956e-01, 0.0),
    8: (-90.0, -1.0782e-01, 1.4456e-01, -7.1287e-02, 3.5977e-02, -2.5216e-02, 1.0184e-02, -1.4878e-03),
    9: (0.76147, 2.225e-02, -1.4888e-01, 2.8522e-01, -2.0153e-01, 6.9552e-02, -1.1625e-02, 7.3728e-04),
    10: (-9.7891, -3.522e-01, 9.7831e-02, 4.0737e-02, -2.4635e-02, 4.6343e-03, -3.6803e-04, 1.1138e-05),
    11: (-6.0318, -2.7516e-01, 1.5583e-01, -6.5002e-02, 1.9346e-02, -4.4485e-03, 8.4115e-04, -7.4558e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411133B1/embodiment-5")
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
