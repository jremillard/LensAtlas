"""US10379322B2/embodiment-12: miniature camera lens, 5 elements, 9.26 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 9.26 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.2, (1.517, 64.2)),  # 1
    (INF, 0.8, None),
    (2.813, 1.37, (1.545, 56.1)),
    (-34.427, 0.046, None),
    (INF, 0.141, None),  # 5: stop
    (-7.228, 0.271, (1.614, 26)),
    (3.558, 0.257, None),
    (8.247, 1.016, (1.671, 19.3)),
    (-6.286, 0.04, None),
    (-10.038, 0.393, (1.544, 56)),  # 10
    (-2.354, 0.04, None),
    (4.684, 0.444, (1.614, 26)),
    (1.435, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 5.2, (1.517, 64.2)),
    (INF, 1.017, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.57851, 1.5197e-03, 3.8647e-03, -3.4947e-03, 1.2769e-03, -1.9132e-04, 0.0, 0.0),
    4: (46.106, 4.1123e-03, -3.5554e-04, 2.8757e-03, -1.6895e-03, 1.9668e-04, 0.0, 0.0),
    6: (-99.0, -1.1046e-01, 1.3995e-01, -8.1721e-02, 2.6987e-02, -4.7326e-03, 3.4313e-04, 0.0),
    7: (-11.765, -1.2735e-01, 1.2807e-01, -5.3415e-02, 5.9384e-03, 3.0098e-03, -1.0884e-03, 1.0186e-04),
    8: (-10.929, -5.1856e-02, -5.343e-04, 2.4522e-02, -1.6235e-02, 4.2871e-03, -5.5731e-04, 2.7584e-05),
    9: (-34.73, 4.5633e-02, -1.2257e-01, 1.2529e-01, -6.7737e-02, 2.0559e-02, -3.4189e-03, 2.4041e-04),
    10: (37.1, 7.004e-02, -1.4223e-01, 1.4298e-01, -6.8396e-02, 1.715e-02, -2.2941e-03, 1.4563e-04),
    11: (-20.435, 3.0202e-02, -8.2264e-02, 1.0514e-01, -6.178e-02, 1.92e-02, -3.2068e-03, 2.3366e-04),
    12: (-3.8473, 4.2433e-02, -1.8011e-01, 2.2502e-01, -1.5497e-01, 5.9089e-02, -1.1684e-02, 9.2082e-04),
    13: (-7.2034, 5.7077e-02, -1.3281e-01, 1.4895e-01, -1.0334e-01, 4.2215e-02, -9.2182e-03, 8.2352e-04),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10379322B2/embodiment-12")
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
