"""US9791666B2/embodiment-3: miniature camera lens, 4 elements, 4.99 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.99 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.38642, 0.86, (1.537, 55.9)),  # 1
    (-41.9942, -0.022, None),
    (INF, 0.112, None),  # 3: stop
    (11.827, 0.23, (1.621, 23.5)),
    (2.245, 1.783, None),  # 5
    (-2.385, 0.25, (1.621, 23.5)),
    (-1.472, 0.061, None),
    (-1.176, 0.327, (1.537, 55.9)),
    (-5.081, 0.3, None),
    (INF, 0.3, (1.51, 64.2)),  # 10
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.0411, 1.7698e-01, -1.388e-01, 1.9652e-01, -2.3023e-01, 1.4863e-01, -4.425e-02),
    2: (45.301, -3.8127e-02, 3.0757e-01, -6.6123e-01, 5.8479e-01, -2.4493e-01, 3.6383e-02),
    4: (6.3303, 9.8169e-02, 1.5353e-01, 6.725e-02, -1.0589e+00, 1.4333e+00, -5.7729e-01),
    5: (1.3256, 2.254e-01, -5.6489e-01, 3.5939e+00, -9.5683e+00, 1.2065e+01, -5.6126e+00),
    6: (-5.1134, -2.745e-01, 4.0331e-01, -1.4688e+00, 9.5696e-01, 9.8274e-01, -8.3505e-01),
    7: (-3.6283, 3.6858e-01, -3.1931e-01, -1.434e+00, 2.3987e+00, -1.0675e+00, 7.7026e-02),
    8: (-0.91103, 9.5903e-01, -1.6811e+00, 1.1657e+00, 1.203e-01, -4.1727e-01, 1.1782e-01),
    9: (14.423, 1.6075e-01, -6.455e-01, 1.0136e+00, -8.0991e-01, 3.218e-01, -4.5561e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9791666B2/embodiment-3")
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
