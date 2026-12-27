"""US10302908B2/embodiment-7: miniature camera lens, 6 elements, 3.305 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.305 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.74016, 0.3, (1.48749, 70.45)),  # 1
    (1.58421, 0.758298, None),
    (2.93118, 0.596215, (1.65, 21.4)),
    (3.88041, 0.338622, None),
    (INF, 0.4, None),  # 5: stop
    (37.19416, 1.596196, (1.565, 58)),
    (-1.75851, 0.05, None),
    (-1.71372, 0.3, (1.65, 21.4)),
    (-3.22275, 0.05, None),
    (-15.9959, 1.692983, (1.565, 58)),  # 10
    (-2.47812, 3.080278, None),
    (-5.10993, 0.537409, (1.65, 21.4)),
    (-25.2301, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, -0.00453, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.261434, 2.23578e-02, 4.41321e-03, -2.42884e-03, 2.09726e-03),
    4: (14.321146, 3.9378e-02, -5.11123e-03, 6.97801e-03, -1.04622e-03),
    6: (50.0, 3.81084e-03, 5.26948e-03, 1.86455e-04, -9.27648e-04),
    7: (-0.054048, -9.16627e-03, 1.89108e-03, 5.88858e-04, 5.19168e-04),
    8: (-0.305679, -8.03831e-03, 6.92978e-04, 8.67368e-04, 4.81945e-04),
    9: (-1.141414, 7.04405e-03, 1.87945e-04, 2.19901e-04, -5.79582e-06),
    10: (-50.0, 3.77482e-03, 6.53841e-04, -2.00729e-05, -2.33137e-06),
    11: (-0.658394, 1.73384e-03, 2.74758e-04, 5.10262e-06, 1.51492e-05),
    12: (1.219597, -3.35769e-03, -3.42151e-04, -3.68568e-05, -4.20823e-06),
    13: (50.0, -2.36695e-03, -3.78363e-04, -7.03267e-06, 3.66849e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302908B2/embodiment-7")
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
