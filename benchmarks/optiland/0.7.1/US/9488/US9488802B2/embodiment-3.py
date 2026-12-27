"""US9488802B2/embodiment-3: miniature camera lens, 6 elements, 2.94 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.94 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.066, None),  # 1: stop
    (2.019, 0.32, (1.535, 56.3)),
    (2.295, 0.086, None),
    (1.639, 0.292, (1.535, 56.3)),
    (2.303, 0.172, None),  # 5
    (4.268, 0.535, (1.535, 56.3)),
    (-3.649, 0.261, None),
    (-0.757, 0.318, (1.65, 21.4)),
    (-1.458, 0.036, None),
    (2.425, 0.954, (1.535, 56.3)),  # 10
    (-0.781, 0.146, None),
    (-95.114, 0.232, (1.535, 56.3)),
    (0.648, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.306, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.0326, -1.5699e-02, 2.8981e-01, -1.0018e+00, 7.8263e-01, 2.0282e+00, -3.6199e+00),
    3: (-20.0, -1.3917e-01, 1.1866e-01, 9.6562e-03, -1.3584e+00, 9.367e-01, -3.4243e-01),
    4: (-7.3636, -2.8035e-01, 4.6914e-01, -1.1926e+00, 9.1184e-01, -1.1254e-01, -1.9141e+00),
    5: (-4.6612, -2.8429e-01, 2.0186e-01, -2.6611e-01, 1.3883e-01, -2.6507e-01, 1.5258e-01),
    6: (-19.78, -1.8369e-01, -8.7536e-02, 1.0439e-01, -1.2512e-01, -9.856e-02, 1.577e-01),
    7: (5.1915, -7.1229e-02, -1.7794e-01, 5.4391e-02, 1.0047e-02, 3.8337e-03, -5.9692e-05),
    8: (-1.6939, 3.4912e-01, -8.8791e-01, 1.1331e+00, -9.2398e-01, 5.8827e-01, -1.9567e-01),
    9: (-2.377, 1.4501e-01, -2.7334e-01, 3.2261e-01, -2.4985e-01, 1.2856e-01, -2.9324e-02),
    10: (-5.0705, -1.6952e-01, 1.6077e-01, -9.3525e-02, 1.4659e-02, 9.9787e-04, 1.1209e-04),
    11: (-5.922, -2.8865e-02, -2.848e-02, 1.022e-01, -8.4239e-02, 2.6674e-02, -2.7428e-03),
    12: (-1.0, -1.4085e-01, 3.7043e-02, -6.5169e-03, 4.1222e-04, 2.0903e-04, -3.1115e-06),
    13: (-5.78, -7.5701e-02, 2.1023e-02, -5.8861e-03, 1.0882e-03, -9.7933e-05, 1.8267e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488802B2/embodiment-3")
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
