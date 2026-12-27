"""US8405755B2/embodiment-1: miniature camera lens, 4 elements, 3.3 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.3 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.07, None),  # 1: stop
    (1.50811, 0.542, (1.53, 55.8)),
    (56.8702, 0.613, None),
    (-0.88083, 0.307, (1.632, 23.4)),
    (-1.75896, 0.13, None),  # 5
    (3.9364, 0.703, (1.53, 55.8)),
    (-3.2791, 0.11, None),
    (0.95153, 0.359, (1.53, 55.8)),
    (0.71543, 0.505, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.2, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 0.099, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.598526, -3.52858e-03, -1.10709e-01, 9.52361e-01, -4.29922e+00, 5.27862e+00, 5.84685e+00, -1.30278e+01),
    3: (0.0, -9.96427e-02, 2.21584e-02, -4.72746e-01, 5.96972e-01, -1.30003e+00, 3.11793e+00, -3.16889e+00),
    4: (-5.21932, -8.33369e-01, 2.1169e+00, -3.7577e+00, 5.26853e+00, -6.07557e+00, 5.19865e+00, -2.45794e+00),
    5: (0.0, -1.81192e-01, 8.8544e-01, -1.41316e+00, 1.82793e+00, -1.45351e+00, 6.31486e-01, -1.15681e-01),
    6: (5.21668, -6.77805e-02, 1.32369e-01, -1.4915e-01, 6.29759e-02, 2.49131e-03, -9.73877e-03, 2.03662e-03),
    7: (0.0, 4.81749e-02, 4.51541e-02, -4.60215e-02, 9.64991e-03, 2.44594e-03, -6.82981e-04, -5.86335e-05),
    8: (-3.8022, -2.25623e-01, 1.25777e-01, -5.78495e-02, 1.84474e-02, -2.78081e-03, 1.40854e-04, -1.37212e-06),
    9: (-2.99628, -1.67256e-01, 7.70112e-02, -2.47152e-02, 3.04145e-03, 6.53407e-04, -2.44938e-04, 2.43698e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8405755B2/embodiment-1")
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
