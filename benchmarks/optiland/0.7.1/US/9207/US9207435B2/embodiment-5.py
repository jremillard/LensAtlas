"""US9207435B2/embodiment-5: miniature camera lens, 5 elements, 2.59 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.59 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.144, 0.356, (1.535, 55.7)),  # 1
    (-20.185, 0.01, None),
    (INF, 0.03, None),  # 3: stop
    (-11.373, 0.182, (1.65, 21.4)),
    (5.482, 0.304, None),  # 5
    (9.494, 0.229, (1.632, 23.4)),
    (13.582, 0.348, None),
    (-11.955, 0.313, (1.65, 21.4)),
    (12.67, 0.07, None),
    (1.136, 0.626, (1.535, 55.7)),  # 10
    (0.961, 0.3, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.226, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.1784, -6.5246e-02, 2.3462e-01, -2.3789e+00, 6.5919e+00, -9.5708e+00, 2.3255e+00, 0.0),
    2: (-1.0, -1.7686e-01, -1.2539e-01, 6.0328e+00, -3.0979e+01, 5.4433e+01, -2.4238e+01, 0.0),
    4: (-26.095, -1.5792e-01, 6.6867e-01, 3.6742e+00, -3.0436e+01, 6.5309e+01, -2.6534e+01, 0.0),
    5: (-29.962, -1.1491e-01, 4.0119e-01, -1.05e+00, -2.4418e+00, 5.5013e-03, 9.4131e+00, 0.0),
    6: (3.4972, -4.6839e-01, -5.1654e-01, -2.7106e+00, 3.4931e+01, -1.6471e+02, 3.1777e+02, -2.2422e+02),
    7: (-29.633, -3.2948e-01, -9.7686e-02, -5.337e+00, 3.2349e+01, -8.5117e+01, 1.0488e+02, -4.4499e+01),
    8: (3.3974, 7.5347e-01, -2.8708e+00, 5.0689e+00, -6.6029e+00, 4.774e+00, -1.8942e+00, 5.3768e-01),
    9: (-1.0, 2.9253e-01, -7.899e-01, 8.1057e-01, -6.4099e-01, 3.8498e-01, -1.3263e-01, 1.8376e-02),
    10: (-1.4665, -8.9979e-01, 9.6687e-01, -6.4906e-01, 2.8481e-01, -7.7726e-02, 1.1889e-02, -7.782e-04),
    11: (-3.3207, -3.957e-01, 4.1633e-01, -3.5025e-01, 1.9217e-01, -6.2639e-02, 1.0799e-02, -7.5355e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207435B2/embodiment-5")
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
