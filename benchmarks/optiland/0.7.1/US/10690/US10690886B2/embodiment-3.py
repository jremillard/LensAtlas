"""US10690886B2/embodiment-3: miniature camera lens, 7 elements, 4.26 mm, f/1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.26 / 1.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.56, None),  # 1: stop
    (1.827, 0.601, (1.545, 56)),
    (4.222, 0.074, None),
    (2.847, 0.23, (1.669, 19.5)),
    (1.837, 0.129, None),  # 5
    (2.699, 0.496, (1.544, 56)),
    (10.046, 0.073, None),
    (INF, 0.311, None),
    (7.68, 0.3, (1.669, 19.5)),
    (6.356, 0.267, None),  # 10
    (-8.695, 0.32, (1.584, 28.2)),
    (14.161, 0.08, None),
    (1.524, 0.386, (1.544, 56)),
    (3.365, 0.391, None),
    (1.955, 0.36, (1.544, 56)),  # 15
    (1.114, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.36282, 1.8523e-03, 9.5536e-03, -1.1684e-02, 1.0548e-02, -8.2327e-03, 2.4391e-03, 0.0, 0.0, 0.0),
    3: (7.2016, -7.146e-02, 2.0869e-01, -3.4574e-01, 2.4656e-01, -8.0763e-02, 1.0871e-02, 0.0, 0.0, 0.0),
    4: (-26.901, -3.043e-02, 2.5882e-01, -5.0574e-01, 4.0948e-01, -1.4193e-01, 1.689e-02, 0.0, 0.0, 0.0),
    5: (-12.244, 4.5343e-02, 1.0957e-01, -2.7002e-01, 1.8775e-01, -2.057e-02, -1.2024e-02, 0.0, 0.0, 0.0),
    6: (-6.7139, -4.2813e-02, 1.1711e-01, -1.1073e-01, -1.4079e-02, 6.3828e-02, -1.8691e-02, 0.0, 0.0, 0.0),
    7: (53.829, -7.3634e-02, 1.0381e-01, -2.4237e-01, 2.9142e-01, -1.8529e-01, 4.8942e-02, 0.0, 0.0, 0.0),
    9: (4.4375, -1.692e-01, 2.9023e-01, -9.8817e-01, 1.6946e+00, -1.6191e+00, 8.0755e-01, -1.6233e-01, 0.0, 0.0),
    10: (12.079, -1.1781e-01, 1.1875e-01, -3.2556e-01, 3.8951e-01, -2.6623e-01, 9.7703e-02, -1.3868e-02, 0.0, 0.0),
    11: (-63.617, 2.7072e-02, -4.929e-02, 1.8057e-01, -2.8685e-01, 2.0525e-01, -7.6868e-02, 1.1903e-02, 0.0, 0.0),
    12: (-11.257, -2.6639e-01, 2.4863e-01, -6.5618e-02, -3.1413e-02, 2.2549e-02, -4.7349e-03, 3.2785e-04, 0.0, 0.0),
    13: (-2.079, -2.1972e-01, 2.9562e-01, -4.7224e-01, 4.686e-01, -2.9873e-01, 1.2172e-01, -3.0263e-02, 4.1479e-03, -2.3889e-04),
    14: (-89.975, 1.7242e-01, -1.8627e-01, 2.0773e-02, 7.2428e-02, -6.4785e-02, 2.7175e-02, -6.1859e-03, 7.2902e-04, -3.476e-05),
    15: (-18.353, -4.6886e-01, 4.5021e-01, -3.1351e-01, 1.4933e-01, -4.5357e-02, 8.5998e-03, -9.8655e-04, 6.2743e-05, -1.7005e-06),
    16: (-6.88, -2.6823e-01, 2.3564e-01, -1.5292e-01, 6.6619e-02, -1.8616e-02, 3.2704e-03, -3.4886e-04, 2.0651e-05, -5.2057e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690886B2/embodiment-3")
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
