"""US8982483B2/embodiment-1: miniature camera lens, 4 elements, 4.47 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.47 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.92247, 0.678, (1.53, 55.8)),
    (-4.7509, 0.323, None),
    (-1.73719, 0.698, (1.633, 23.4)),
    (-3.8451, 0.601, None),  # 5
    (12.2549, 0.639, (1.53, 55.8)),
    (-3.2674, 0.769, None),
    (-0.61275, 0.462, (1.53, 55.8)),
    (-0.97824, 0.3, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.476, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.84204, -2.8263e-03, -2.84401e-02, -7.93381e-03, -8.26703e-02, -4.39349e-08),
    3: (18.2053, -4.64889e-02, -7.72824e-02, 4.01797e-02, -2.84651e-02, -8.03451e-08),
    4: (0.574423, 7.90065e-02, -5.88125e-02, 1.19258e-01, -2.29108e-02, -8.09628e-08),
    5: (5.56985, 8.33104e-02, 7.34441e-03, -1.36377e-02, 4.25786e-02, -1.15569e-02),
    6: (-20.0, -2.47682e-02, -2.36855e-02, 7.64339e-03, -5.22662e-03, -1.56859e-03),
    7: (0.517658, -2.37726e-02, -1.93456e-02, 2.40815e-02, -8.98897e-03, 9.47315e-04),
    8: (-1.31508, 5.57452e-02, -4.86269e-03, 3.15268e-03, -1.09902e-03, 2.88826e-05),
    9: (-1.78553, 8.06527e-02, -1.54248e-02, -1.40563e-03, 3.97302e-04, -2.72688e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8982483B2/embodiment-1")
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
