"""US9091801B2/embodiment-1: miniature camera lens, 5 elements, 3.82 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.82 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.857, 0.528, (1.544, 55.9)),
    (-9.706, 0.06, None),
    (-2.539, 0.399, (1.583, 30.2)),
    (-2.253, 0.1, None),  # 5
    (3.166, 0.265, (1.65, 21.4)),
    (1.67, 0.518, None),
    (8.634, 0.567, (1.53, 55.8)),
    (6.045, 0.304, None),
    (2.25, 0.846, (1.535, 55.7)),  # 10
    (1.655, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.0246, -1.9827e-02, 1.4052e-03, -3.4011e-01, 4.488e-01, -3.3542e-01, -7.8802e-02),
    3: (-1.0, -3.4712e-01, 1.3032e-01, 1.0407e+00, -2.6311e+00, 1.8683e+00, -2.067e-01),
    4: (6.5958, -9.3802e-02, 5.384e-01, 2.3407e-01, -1.6947e+00, 1.3857e+00, 0.0),
    5: (-6.5807, 2.1652e-01, -6.9872e-03, -3.7677e-01, 1.9671e-01, -4.2291e-02, 0.0),
    6: (-1.0, 3.3947e-02, -6.7734e-02, -2.6786e-01, 4.0194e-01, -2.5386e-01, 0.0),
    7: (-6.3823, 1.3713e-02, 5.6619e-02, -1.1087e-01, -1.4047e-02, 1.5838e-01, -8.2604e-02),
    8: (-1.0, -2.1767e-02, 2.5524e-02, -7.399e-02, 6.5783e-02, -3.6985e-02, 8.8002e-03),
    9: (-10.0, -1.4164e-01, 1.1626e-01, -5.1717e-02, 9.258e-03, 6.1947e-04, -3.3838e-04),
    10: (-0.58973, -2.6532e-01, 4.5104e-02, 1.4261e-02, -4.0166e-03, -1.2517e-04, 5.7627e-05),
    11: (-0.80076, -1.7669e-01, 5.7785e-02, -1.7371e-02, 3.4365e-03, -3.9952e-04, 2.0098e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9091801B2/embodiment-1")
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
