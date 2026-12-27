"""US7660049B2/embodiment-2: miniature camera lens, 4 elements, 3.88 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.88 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.023, None),  # 1: stop
    (2.77018, 0.45, (1.543, 60.3)),
    (1.47571, 0.315, None),
    (1.63115, 1.6, (1.543, 60.3)),
    (-1.17569, 0.311, None),  # 5
    (-0.60742, 0.844, (1.583, 30.2)),
    (-2.30829, 0.07, None),
    (2.06716, 1.6, (1.53, 55.8)),
    (9.7891, 0.2, None),
    (INF, 0.3, (1.517, 64.1)),  # 10
    (INF, 0.2, None),
    (INF, 0.46, (1.517, 64.1)),
    (INF, 0.544, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-23.7038, 1.47536e-02, -6.6091e-02, 1.34208e-01, -1.23247e-01, 0.0),
    3: (-7.47166, -1.84773e-03, -4.46794e-02, 8.63422e-02, -5.4914e-02, 0.0),
    4: (-3.73352, -2.92589e-02, 3.66751e-02, -4.30011e-02, 2.309245e-02, -4.24698e-03),
    5: (-0.794688, 4.70838e-02, 9.23417e-03, -1.45041e-02, 4.71118e-03, 0.0),
    6: (-1.64956, 1.23117e-01, -5.30891e-02, -1.07191e-04, 1.17912e-02, 0.0),
    7: (-4.6896, 7.56804e-02, -2.31918e-02, 6.67447e-03, -1.33137e-03, 0.0),
    8: (-6.7911, 1.68079e-04, -6.8625e-03, 1.76015e-03, -3.60373e-04, 0.0),
    9: (19.3021, 8.4949e-03, -6.94995e-03, 6.35681e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7660049B2/embodiment-2")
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
