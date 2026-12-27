"""US9791666B2/embodiment-6: miniature camera lens, 4 elements, 3.76 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.76 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.9, 0.886, (1.544, 55.9)),  # 1
    (-2.573, -0.131, None),
    (INF, 0.181, None),  # 3: stop
    (-4.529, 1.228, (1.639, 23.5)),
    (5.56, 0.597, None),  # 5
    (-98.696, 0.422, (1.639, 23.5)),
    (-2.105, 0.273, None),
    (-1.169, 0.313, (1.639, 23.5)),
    (-46.895, 0.3, None),
    (INF, 0.145, (1.517, 64.2)),  # 10
    (INF, 0.186, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.6344, 1.181e-01, -1.5522e-01, 8.9876e-02, -6.2031e-02, 0.0, 0.0),
    2: (-0.16664, -4.918e-03, -4.3174e-02, 5.452e-03, 0.0, 0.0, 0.0),
    4: (7.3367, 4.6047e-02, -3.8049e-02, 2.3806e-01, -6.8427e-01, 1.0061e+00, -5.4647e-01),
    5: (-5.895, 3.8684e-02, -1.0388e-03, -8.7572e-02, 4.6237e-01, -8.0735e-01, 4.628e-01),
    6: (-1.0, -3.8483e-02, 6.3615e-02, -9.0359e-01, 1.183e+00, -7.7481e-01, 0.0),
    7: (3.2467, 2.4327e-01, 3.3698e-01, -2.4048e+00, 4.0316e+00, -3.25e+00, 1.1449e+00),
    8: (-3.3326, 4.1416e-01, -8.3842e-01, 3.2452e-01, 5.1742e-02, 2.4397e-01, -1.7814e-01),
    9: (-1.0, 2.578e-01, -6.3614e-01, 6.3318e-01, -3.57e-01, 1.1654e-01, -1.6691e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9791666B2/embodiment-6")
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
