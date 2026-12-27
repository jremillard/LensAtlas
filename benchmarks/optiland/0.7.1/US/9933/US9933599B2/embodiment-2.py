"""US9933599B2/embodiment-2: miniature camera lens, 5 elements, 3.306 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.306 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.049078, None),  # 1: stop
    (1.75065, 0.487124, (1.565, 58)),
    (4.73413, 0.416938, None),
    (3.23392, 0.2, (1.65, 21.4)),
    (2.16694, 0.12231, None),  # 5
    (3.48026, 0.2, (1.65, 21.4)),
    (14.95253, 0.181416, None),
    (-1.65373, 0.771613, (1.565, 58)),
    (-0.86691, 0.05, None),
    (2.51087, 0.483314, (1.607, 26.6)),  # 10
    (0.8898, 0.6, None),
    (INF, 0.2, (1.517, 6.42)),
    (INF, 0.737285, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.419218, -6.62704e-03, 1.05603e-02, -4.8259e-02, 2.26043e-02, 3.79786e-03, -2.63531e-02),
    3: (3.175133, -5.55893e-02, -2.40347e-02, -1.68115e-02, -3.88571e-02, 2.70865e-02, -7.64281e-03),
    4: (-38.827258, -1.00127e-01, -3.6612e-02, -1.56711e-01, 4.08553e-02, 1.19529e-01, -3.49726e-02),
    5: (-19.320767, -3.41429e-02, -4.58655e-02, -2.35104e-02, -1.26842e-02, 3.15654e-02, -3.02012e-02),
    6: (-36.453671, -6.90489e-02, -1.37913e-02, -3.41411e-02, 8.4594e-03, 7.60279e-03, -2.8394e-02),
    7: (50.0, -6.50822e-02, -4.85973e-04, 3.48079e-03, -7.09541e-03, 6.07597e-04, 9.11591e-03),
    8: (-8.041872, -7.12174e-03, 8.5095e-02, 1.80904e-02, -5.64146e-02, 1.3245e-02, 2.54256e-03),
    9: (-3.717962, -8.86808e-02, 2.9104e-02, 1.38074e-02, -1.56903e-03, -3.37648e-03, 1.56183e-04),
    10: (1.228396, -2.2434e-01, 5.29603e-02, -1.87357e-02, -1.03519e-02, 1.191e-02, -3.75988e-03),
    11: (-6.290971, -8.6291e-02, 1.62831e-02, -2.94562e-03, 1.13385e-04, 2.73196e-05, -1.21416e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9933599B2/embodiment-2")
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
