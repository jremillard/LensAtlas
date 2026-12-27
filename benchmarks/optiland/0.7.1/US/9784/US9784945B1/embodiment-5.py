"""US9784945B1/embodiment-5: wide-angle lens, 4 elements, 1.94 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.94 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-39.986, 0.77, (1.544, 55.9)),  # 1
    (2.231, 1.326, None),
    (INF, 0.144, None),  # 3: stop
    (3.195, 1.116, (1.544, 55.9)),
    (-1.437, 0.588, None),  # 5
    (-2.266, 0.626, (1.535, 55.7)),
    (-1.688, 0.143, None),
    (2.941, 0.55, (1.64, 23.3)),
    (1.688, 0.42, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-89.548, 1.4806e-01, -8.3923e-02, 3.6596e-02, -1.2125e-02, 2.2387e-03, -1.6678e-04),
    2: (-2.9409, 2.4889e-01, 2.5605e-01, -9.6298e-01, 1.2772e+00, -8.421e-01, 2.2635e-01),
    4: (-57.029, 1.6191e-01, -5.0193e-01, 8.5874e-01, -9.0979e-01, 3.9963e-01, 4.0746e-02),
    5: (0.18764, 8.0079e-02, -4.3654e-02, -1.0582e-02, 1.5989e-02, 4.2874e-04, 9.3406e-04),
    6: (0.08697, 3.1587e-01, -2.3627e-01, 2.1671e-01, -2.2962e-01, 1.3286e-01, -2.8086e-02),
    7: (-1.04, 1.9163e-01, -7.0081e-02, 1.1811e-01, -1.4135e-01, 7.4073e-02, -1.4298e-02),
    8: (-0.4506, -1.723e-01, 9.1784e-02, -2.0389e-01, 1.8002e-01, -5.8173e-02, 5.245e-03),
    9: (-0.2736, -5.1439e-02, -8.8954e-02, 6.0375e-02, -2.0021e-02, 3.5143e-03, -2.9355e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9784945B1/embodiment-5")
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
