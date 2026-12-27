"""US10379322B2/embodiment-5: miniature camera lens, 5 elements, 9.58 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 9.58 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.0, (1.517, 64.2)),  # 1
    (INF, 0.5, None),
    (2.934, 0.643, (1.511, 56.8)),
    (12.05, 0.174, None),
    (INF, 0.236, None),  # 5: stop
    (-5.806, 0.329, (1.584, 28.2)),
    (2.755, 0.381, None),
    (INF, 0.132, None),
    (2.654, 0.956, (1.582, 30.2)),
    (-6.186, 0.04, None),  # 10
    (-15.509, 0.557, (1.544, 56)),
    (-2.717, 0.04, None),
    (10.769, 0.533, (1.582, 30.2)),
    (1.81, 2.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 4.711, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.30262, 2.6338e-03, 3.2838e-03, -3.5323e-03, 1.0837e-03, -2.1761e-04, 0.0, 0.0),
    4: (37.625, 1.084e-02, -1.8539e-03, 1.7259e-03, -1.7168e-03, 2.0547e-04, 0.0, 0.0),
    6: (-69.116, -1.1576e-01, 1.4038e-01, -8.1923e-02, 2.6572e-02, -4.6672e-03, 3.4413e-04, 0.0),
    7: (-7.6162, -1.2401e-01, 1.2857e-01, -5.45e-02, 5.9707e-03, 3.077e-03, -1.0858e-03, 1.0088e-04),
    9: (-2.6257, -4.8513e-02, -3.219e-03, 2.5186e-02, -1.5418e-02, 4.2983e-03, -5.5767e-04, 2.6189e-05),
    10: (-71.547, 3.3808e-02, -1.1703e-01, 1.2602e-01, -6.8496e-02, 2.0552e-02, -3.3104e-03, 2.2923e-04),
    11: (-17.768, 8.1615e-02, -1.5104e-01, 1.4068e-01, -6.7438e-02, 1.7202e-02, -2.343e-03, 1.3949e-04),
    12: (-24.051, 5.8058e-03, -7.5513e-02, 1.0399e-01, -6.3171e-02, 1.9799e-02, -3.2087e-03, 2.1371e-04),
    13: (21.332, 5.4692e-02, -1.7148e-01, 2.242e-01, -1.5597e-01, 5.9261e-02, -1.1656e-02, 9.3028e-04),
    14: (-10.18, 9.6458e-02, -1.4123e-01, 1.499e-01, -1.0373e-01, 4.2505e-02, -9.2926e-03, 8.3277e-04),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 9, 4: 11, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10379322B2/embodiment-5")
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
