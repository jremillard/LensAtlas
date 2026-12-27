"""US9030761B2/embodiment-3: miniature camera lens, 3 elements, 3.07 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.07 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.043, None),  # 1: stop
    (1.947, 0.994, (1.607, 26.6)),
    (4.571, 0.246, None),
    (-1.785, 0.575, (1.544, 55.9)),
    (-1.247, 0.09, None),  # 5
    (0.973, 0.35, (1.535, 55.7)),
    (0.792, 1.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.419, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2689, -9.1085e-02, 1.3762e+00, -8.7212e+00, 2.5701e+01, -3.5436e+01, 3.2095e+01, -2.228e+01),
    3: (0.90875, 4.7385e-01, -1.7302e+00, 4.9195e+00, -1.1181e+01, 1.7645e+01, -1.6183e+01, 6.3018e+00),
    4: (-17.506, 4.8269e-01, 1.3122e-01, -2.8507e+00, 7.1847e+00, -9.4427e+00, 6.5442e+00, -1.9115e+00),
    5: (-0.23104, 4.4701e-01, -1.8062e-01, 1.8746e-02, 2.5299e-01, -3.633e-01, 1.859e-01, -3.1598e-02),
    6: (-1.7532, -1.278e-01, 4.8297e-02, -9.7496e-03, 9.5767e-04, 1.4877e-04, -5.8714e-05, 4.697e-06),
    7: (-3.1769, -1.9919e-02, -1.9048e-02, 1.4407e-02, -4.8822e-03, 1.0623e-03, -1.3584e-04, 7.1404e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9030761B2/embodiment-3")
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
