"""US8817385B2/embodiment-2: miniature camera lens, 5 elements, 3.47 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.47 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.391, 0.508, (1.544, 55.9)),  # 1
    (7.954, 0.054, None),
    (INF, 0.137, None),  # 3: stop
    (4.737, 0.281, (1.64, 23.3)),
    (1.806, 0.194, None),  # 5
    (10.327, 0.645, (1.544, 55.9)),
    (-0.935, 0.1, None),
    (-0.71, 0.26, (1.64, 23.3)),
    (-1.057, 0.283, None),
    (-3.861, 0.839, (1.535, 56.3)),  # 10
    (2.366, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.299, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.7327, -4.5182e-02, 1.6646e-01, -6.4062e-01, 1.2895e+00, -1.2323e+00, 4.3612e-01, 0.0),
    2: (-21.749, -7.9929e-02, 1.3697e-01, 1.4322e-01, -3.1997e-01, -6.0167e-01, 1.0544e+00, 0.0),
    4: (-1.0, -4.0665e-01, 5.4112e-01, -6.4631e-01, 6.1596e-01, -1.3258e+00, 6.8644e-01, 0.0),
    5: (-3.7331, -2.9371e-01, 6.3047e-01, -4.978e-01, -5.4828e-02, 2.7868e-01, -1.002e-01, 0.0),
    6: (3.0, -1.1916e-01, 5.0584e-02, 4.8359e-01, -3.2792e-01, -1.5689e+00, 3.0315e+00, -1.6482e+00),
    7: (-0.11358, 4.7597e-01, -2.8099e-02, -7.2415e-02, 1.4124e-01, -5.6696e-01, 1.446e-01, 3.4678e-01),
    8: (-2.219, 5.4011e-01, -5.8427e-01, 6.4183e-01, -8.6029e-01, 2.4896e-01, 2.8557e-01, -3.3587e-01),
    9: (-1.203, 3.4665e-01, -3.534e-01, 1.8021e-01, 5.8915e-02, -9.9669e-02, -5.9602e-02, 5.0325e-02),
    10: (-1.3384, -3.3107e-01, 1.0374e-01, -6.4843e-02, -5.9825e-02, 4.4344e-02, -4.3851e-03, -5.0551e-04),
    11: (-13.017, -1.1494e-01, 5.2351e-02, -2.4907e-02, 6.5572e-03, -9.1147e-04, 2.8871e-05, 9.1597e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817385B2/embodiment-2")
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
