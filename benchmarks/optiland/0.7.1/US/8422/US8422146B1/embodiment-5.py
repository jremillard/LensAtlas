"""US8422146B1/embodiment-5: miniature camera lens, 4 elements, 2.83 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.83 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.22513, 0.43, (1.569, 71.3)),  # 1
    (5.1684, 0.061, None),
    (INF, 0.273, None),  # 3: stop
    (-5.4933, 0.2, (1.64, 23.3)),
    (21.0526, 0.275, None),  # 5
    (-2.44614, 0.85, (1.544, 55.9)),
    (-0.58945, 0.05, None),
    (-31.25, 0.399, (1.544, 55.9)),
    (0.7199, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.72302, 5.85386e-01, -1.0337e+00, 1.90472e+00, -2.54783e+00, 1.89741e+00, -1.4288e+00),
    2: (-14.5937, 4.24171e-03, -4.16171e-01, 7.53854e-01, 4.66758e+00, -3.83481e+01, 6.55804e+01),
    4: (0.000000000000000178895, -2.00849e-01, 5.11806e-01, -7.77531e+00, 3.77571e+01, -9.4861e+01, 9.35607e+01),
    5: (-30.0, 3.35027e-02, -2.46519e-01, 1.66322e+00, -6.86968e+00, 1.48557e+01, -1.19147e+01),
    6: (7.18988, -7.0195e-04, 3.99547e-01, -1.71906e+00, 5.49143e+00, -7.1421e+00, 3.7024e+00),
    7: (-4.0318, -5.18019e-01, 9.97164e-01, -1.4928e+00, 1.26905e+00, -3.13582e-01, -5.23635e-02),
    8: (-15.9271, -1.44445e-01, 4.04786e-02, 4.37325e-02, -2.75077e-02, 5.1027e-03, -2.90648e-04),
    9: (-7.60698, -1.67061e-01, 1.00632e-01, -4.78807e-02, 1.116e-02, -6.44249e-04, -1.20078e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8422146B1/embodiment-5")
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
