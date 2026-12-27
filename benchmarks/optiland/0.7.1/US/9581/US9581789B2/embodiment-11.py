"""US9581789B2/embodiment-11: miniature camera lens, 5 elements, 5.53 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.53 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.374, 0.758, (1.544, 55.9)),  # 1
    (45.995, 0.031, None),
    (INF, 0.019, None),  # 3: stop
    (82.637, 0.361, (1.64, 23.3)),
    (2.876, 0.277, None),  # 5
    (-26.613, 0.494, (1.639, 23.5)),
    (-11.291, 0.059, None),
    (-9.114, 0.359, (1.514, 56.8)),
    (88.675, 1.278, None),
    (-2.757, 0.479, (1.535, 55.7)),  # 10
    (-24.528, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.502, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.7654, 2.5795e-01, -2.4849e-01, 2.4507e-01, -1.9675e-01, 9.1014e-02, -2.7595e-02),
    2: (-35.082, -1.0447e-01, 1.2135e-01, -3.7799e-02, -8.4338e-02, 4.3908e-02, -5.5258e-03),
    4: (10.254, -1.804e-02, 1.5924e-01, 6.0597e-01, -2.5529e+00, 3.5472e+00, -1.7504e+00),
    5: (-0.23143, 1.3401e-01, 9.1214e-02, 1.3194e+00, -5.0213e+00, 9.3781e+00, -6.3257e+00),
    6: (45.106, -1.4119e-01, 3.1697e-01, -3.2851e-01, 7.7854e-01, -5.2973e-01, 0.0),
    7: (-1.7476, -3.7925e-01, 1.4551e+00, -3.6285e+00, 4.8626e+00, -2.4732e+00, 0.0),
    8: (-34.179, -1.8349e-01, 1.1412e+00, -2.74e+00, 1.7387e+00, 1.6776e+00, -1.8365e+00),
    9: (90.0, 1.5514e-01, 1.8665e-01, -9.4354e-01, 1.1952e+00, -6.7143e-01, 1.4435e-01),
    10: (-31.616, -2.1533e-01, 1.6816e-01, -5.5603e-02, 1.2342e-03, -1.8231e-03, 1.18e-03),
    11: (-0.99922, -9.7426e-02, 2.4235e-02, 1.2008e-02, -9.8865e-03, 1.8653e-03, -9.5914e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-11")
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
