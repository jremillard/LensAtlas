"""US9599792B2/embodiment-3: miniature camera lens, 6 elements, 4.561 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.561 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.0686, None),  # 1: stop
    (3.4865, 0.4361, (1.565, 58)),
    (17.2377, 0.3521, None),
    (-50.9627, 0.6286, (1.565, 58)),
    (-3.0276, 0.05, None),  # 5
    (6.0954, 0.2356, (1.65, 21.4)),
    (6.6237, 0.05, None),
    (4.0832, 0.23, (1.65, 21.4)),
    (1.8448, 0.4428, None),
    (-24.1872, 1.2019, (1.583, 30.2)),  # 10
    (-2.1739, 0.9985, None),
    (-2.6099, 0.5638, (1.583, 30.2)),
    (5.1905, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.1959, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.26219, -1.00491e-02, -1.89196e-02, -6.60783e-03, 2.66137e-03, 0.0, 0.0),
    3: (-50.0, -4.12822e-02, -1.90263e-02, 7.34859e-03, -8.2076e-04, 0.0, 0.0),
    4: (50.0, 1.13503e-02, -9.05087e-03, 1.56863e-02, -4.17823e-03, 0.0, 0.0),
    5: (1.420274, 2.20076e-02, 3.63347e-04, 1.37146e-04, -3.81348e-05, 0.0, 0.0),
    6: (-50.0, -7.23063e-02, -1.70081e-02, 7.93275e-03, 4.8096e-04, 0.0, 0.0),
    7: (-14.945968, -6.01176e-02, -9.38672e-03, 4.70441e-03, -2.27539e-04, 0.0, 0.0),
    8: (-50.0, -6.41376e-03, -1.02221e-03, -5.18485e-03, 4.80884e-04, -5.9872e-06, 2.39906e-06),
    9: (-7.791226, 8.2709e-03, -8.13405e-04, -2.09856e-03, 6.12072e-04, -6.23353e-05, 2.14143e-05),
    10: (-50.0, 1.45944e-02, 3.35809e-03, -7.94148e-04, 9.26689e-05, 1.72413e-04, -5.17596e-05),
    11: (-3.230262, -1.0042e-02, 1.59572e-03, 1.18935e-03, -2.35518e-04, 0.0, 0.0),
    12: (0.697209, -2.51618e-02, 1.24433e-02, -4.64377e-03, 5.45735e-04, 1.13893e-06, -7.24199e-08),
    13: (-50.0, -1.82176e-02, 1.91063e-03, -2.2352e-04, -3.87303e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9599792B2/embodiment-3")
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
