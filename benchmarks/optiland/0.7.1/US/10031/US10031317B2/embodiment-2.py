"""US10031317B2/embodiment-2: miniature camera lens, 3 elements, 3.88 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.88 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.948, 0.521, (1.544, 55.9)),  # 1
    (19.628, 0.04, None),
    (INF, 0.04, None),  # 3: stop
    (15.631, 0.435, (1.639, 23.5)),
    (1.402, 0.808, None),  # 5
    (-1.102, 0.58, (1.614, 25.6)),
    (-1.301, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.923, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.8012, 6.565e-02, 3.2079e-01, -9.5614e-01, 1.599e+00, -9.9983e-01, 0.0),
    2: (38.512, -4.9348e-02, -6.7973e-02, 3.7366e-02, 6.4102e-01, -7.4734e-01, 0.0),
    4: (-68.783, -2.4327e-02, 2.1246e-02, -1.3059e-01, 1.5257e+00, -1.716e+00, 0.0),
    5: (-61.677, 2.7293e+00, -2.1292e+01, 1.4514e+02, -5.802e+02, 1.2666e+03, -1.0836e+03),
    6: (1.0694, -1.3622e-01, -4.5937e-01, 2.4984e+00, -7.7323e+00, 9.8472e+00, 3.2278e+00),
    7: (-0.471, -8.3913e-02, -2.9285e-01, 8.7166e-01, -1.6137e+00, 1.388e+00, -4.5135e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031317B2/embodiment-2")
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
