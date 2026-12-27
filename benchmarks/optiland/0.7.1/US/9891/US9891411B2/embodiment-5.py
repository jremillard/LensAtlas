"""US9891411B2/embodiment-5: miniature camera lens, 5 elements, 3.937 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.937 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.031, None),  # 1: stop
    (2.302381135, 0.761, (1.515, 56.55)),
    (10.74377054, 0.0, None),
    (INF, 0.282, None),
    (7.812128374, 0.361, (1.642, 22.46)),  # 5
    (4.421094839, 0.155, None),
    (7.808758551, 0.34, (1.545, 55.96)),
    (7.663703119, 0.395, None),
    (13.81304086, 0.742, (1.545, 55.96)),
    (-1.650220635, 0.303, None),  # 10
    (3.460875874, 0.5, (1.515, 56.55)),
    (0.985857293, 0.461, None),
    (INF, 0.42, (1.517, 64.13)),
    (INF, 0.58, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-5.336745, 2.985777e-02, 4.51703e-02, -1.604871e-01, 2.301663e-01, -1.95443e-01, 9.013439e-02, -1.846322e-02, 5.170214e-05),
    3: (26.49605, -4.674052e-02, -2.63769e-02, -1.439785e-02, 1.664371e-02, -1.869822e-03, -4.155792e-03, 1.154699e-03, 0.0),
    5: (-89.99883, -1.342554e-03, -2.064233e-01, 3.438983e-01, -5.392155e-01, 5.100795e-01, -2.430885e-01, 4.577762e-02, 0.0),
    6: (-41.56327, 5.09917e-02, -1.037766e-01, 1.421519e-01, -1.783075e-01, 1.460551e-01, -6.423941e-02, 1.101323e-02, 0.0),
    7: (-13.85068, -1.177711e-01, 7.334957e-02, 5.462286e-02, -9.1846e-02, 5.317056e-02, -1.356383e-02, 1.293691e-03, 0.0),
    8: (-89.99999, -1.409531e-01, 8.434419e-02, -1.60847e-01, 2.347512e-01, -1.843923e-01, 7.598789e-02, -1.203887e-02, 0.0),
    9: (10.64204, 1.641834e-02, 1.413628e-02, -7.982948e-02, 7.86331e-02, -4.373871e-02, 1.308142e-02, -1.72227e-03, 0.0),
    10: (-3.562648, 2.608929e-02, 4.961555e-02, -7.304954e-02, 4.304671e-02, -1.491109e-02, 2.870592e-03, -2.280135e-04, 0.0),
    11: (-89.99972, -1.293398e-01, 5.109e-02, -2.637663e-02, 9.966566e-03, -1.99967e-03, 2.000548e-04, -7.991174e-06, 0.0),
    12: (-4.79809, -7.681466e-02, 3.119816e-02, -9.94043e-03, 2.079804e-03, -2.692596e-04, 1.931127e-05, -5.899494e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9891411B2/embodiment-5")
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
