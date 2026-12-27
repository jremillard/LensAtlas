"""US8284291B2/embodiment-6: miniature camera lens, 5 elements, 3.9 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.56357, 0.469, (1.543, 56.5)),
    (-21.93906, 0.172, None),
    (-16.34116, 0.29, (1.65, 21.4)),
    (4.46676, 0.332, None),  # 5
    (17.16726, 0.29, (1.634, 23.8)),
    (24.04366, 0.299, None),
    (-2.88229, 0.802, (1.543, 56.5)),
    (-1.01336, 0.379, None),
    (-3.05045, 0.521, (1.543, 56.5)),  # 10
    (1.76739, 0.6, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.292, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-8.29756, 2.33696e-01, -3.42168e-01, 3.4165e-01, -3.73908e-01, 1.88023e-02, -1.58604e-02),
    3: (-1.0, -7.3656e-02, -5.71297e-02, 3.04855e-02, -2.86502e-02, -3.24937e-01, 1.07379e-01),
    4: (-1.0, 5.7209e-03, 6.34244e-02, 3.37777e-01, -1.11438e+00, 1.4225e+00, -7.16391e-01),
    5: (-7.12689, 2.4128e-02, 1.62705e-01, 6.9824e-02, -3.35739e-01, 4.47504e-01, -1.6743e-01),
    6: (99.597, -2.19943e-01, -1.49831e-01, 5.0289e-01, -4.94133e-01, 2.67222e-01, 0.0),
    7: (-1.0, -1.48427e-01, -9.42244e-02, 1.87799e-01, -4.94518e-02, 3.59743e-03, 0.0),
    8: (4.22712, 1.74931e-02, 8.14274e-02, -2.17904e-01, 2.9833e-01, -1.69648e-01, 3.58441e-02),
    9: (-3.49452, -1.19094e-01, 1.57133e-01, -1.26899e-01, 6.61563e-02, -1.66679e-02, 1.18348e-03),
    10: (-5.68596, -2.13969e-03, -2.98291e-02, 1.14989e-02, -8.5691e-04, -1.8472e-04, 2.35571e-05),
    11: (-11.7232, -5.13849e-02, 1.58461e-02, -6.47203e-03, 1.64553e-03, -2.32008e-04, 1.33017e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8284291B2/embodiment-6")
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
