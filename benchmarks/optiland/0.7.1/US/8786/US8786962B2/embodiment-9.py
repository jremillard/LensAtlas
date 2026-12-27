"""US8786962B2/embodiment-9: miniature camera lens, 5 elements, 4.12 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.12 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.23, None),  # 1: stop
    (1.4278, 0.528, (1.544, 55.9)),
    (10.4465, 0.122, None),
    (6.3651, 0.245, (1.64, 23.3)),
    (2.12015, 0.331, None),  # 5
    (16.7342, 0.281, (1.544, 55.9)),
    (-5.4758, 0.463, None),
    (-0.80711, 0.296, (1.64, 23.3)),
    (-1.00839, 0.126, None),
    (2.28036, 0.895, (1.544, 55.9)),  # 10
    (1.9749, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.614, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0733966, 7.99575e-04, 3.73615e-02, -1.29928e-01, 2.01181e-01, -1.22336e-01, -4.05439e-02, 0.0),
    3: (14.3813, -1.12178e-01, 2.03321e-01, -2.24148e-01, 2.21329e-02, -1.43616e-02, -7.39386e-04, 0.0),
    4: (-41.6987, -2.38832e-01, 5.2163e-01, -5.11807e-01, 1.3095e-01, -3.6489e-02, 9.82225e-02, 0.0),
    5: (-4.95665, -1.35025e-01, 4.33015e-01, -3.66398e-01, 1.53048e-01, -7.20635e-02, 1.36283e-01, 0.0),
    6: (-75.6432, -1.34166e-01, -1.10641e-01, 2.05193e-01, -4.433e-02, -2.38203e-01, 3.99472e-01, -1.85724e-01),
    7: (-100.0, -1.03734e-01, -6.55337e-02, 8.44413e-02, 4.08417e-02, 1.6178e-02, -2.66998e-02, 9.04406e-04),
    8: (-3.11431, 4.12233e-02, -3.35428e-01, 4.73909e-01, -1.68392e-01, -3.92614e-03, -5.6161e-03, 0.0),
    9: (-0.673728, 1.813e-01, -1.35208e-01, 6.91017e-02, 6.31446e-02, -1.63899e-02, -2.68851e-02, 9.46199e-03),
    10: (-23.2157, -1.49956e-01, 4.88948e-02, -1.21224e-02, 2.1463e-03, 5.28368e-04, -2.36927e-04, 1.68848e-05),
    11: (-11.9967, -7.79433e-02, 2.31545e-02, -7.76169e-03, 1.68707e-03, -2.14977e-04, 1.0303e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8786962B2/embodiment-9")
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
