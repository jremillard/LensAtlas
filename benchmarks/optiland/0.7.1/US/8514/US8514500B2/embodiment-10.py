"""US8514500B2/embodiment-10: miniature camera lens, 5 elements, 3.96 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.11, None),  # 1: stop
    (1.50401, 0.549, (1.544, 55.9)),
    (18.5008, 0.183, None),
    (-24.05, 0.24, (1.65, 21.4)),
    (6.2041, 0.691, None),  # 5
    (-1.06954, 0.484, (1.544, 55.9)),
    (-0.83884, 0.05, None),
    (3.348, 0.66, (1.544, 55.9)),
    (1.13343, 0.292, None),
    (16.331, 0.383, (1.544, 55.9)),  # 10
    (-13.8481, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.475, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.854867, 1.31296e-02, -2.54746e-02, -3.11715e-03, -1.73848e-01, 2.40769e-01, -2.21709e-01, -4.71635e-02),
    3: (-1.0, -1.06756e-01, -6.89907e-02, -2.01285e-02, -3.7518e-02, -2.05195e-03, 5.40724e-02, -7.00843e-02),
    4: (-1.0, -5.15852e-02, 7.63449e-02, -3.18783e-02, -8.79952e-02, 2.35811e-01, -7.90539e-02, -9.46752e-03),
    5: (-96.0819, 1.12195e-01, 4.70086e-02, 1.22115e-01, -1.02047e-01, -9.79744e-02, 2.90414e-01, -1.2586e-01),
    6: (-4.64904, -3.62072e-01, 1.73203e-01, 1.65155e-01, 2.33623e-02, -5.14093e-01, 6.62399e-01, -3.28604e-01),
    7: (-1.50696, -2.54688e-02, -4.3306e-02, 4.79982e-02, 7.56747e-02, -2.24009e-02, -3.95209e-02, 1.55128e-02),
    8: (-73.5004, -5.36306e-02, 3.41901e-02, -1.19622e-02, 9.70526e-04, 2.04974e-04, -2.46073e-05, 0.0),
    9: (-7.61578, -6.85795e-02, 2.18428e-02, -6.70308e-03, 7.84253e-04, -1.77762e-06, -5.44589e-06, 0.0),
    10: (-56.4792, -1.61651e-02, -9.60448e-04, 6.10677e-04, 1.35131e-05, -1.04791e-05, 0.0, 0.0),
    11: (-70.0, -1.06425e-02, 4.0835e-03, -2.99713e-04, -3.59557e-05, 2.71672e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514500B2/embodiment-10")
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
