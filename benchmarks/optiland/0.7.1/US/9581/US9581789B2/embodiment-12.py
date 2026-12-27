"""US9581789B2/embodiment-12: miniature camera lens, 5 elements, 5.75 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.75 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.373, 0.758, (1.535, 55.7)),  # 1
    (35.573, 0.031, None),
    (INF, 0.019, None),  # 3: stop
    (51.756, 0.371, (1.64, 23.3)),
    (2.861, 0.277, None),  # 5
    (113.987, 0.545, (1.639, 23.5)),
    (60.249, 0.059, None),
    (-207.683, 0.355, (1.514, 56.8)),
    (18.321, 1.279, None),
    (-2.75, 0.447, (1.535, 55.7)),  # 10
    (-23.903, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.573, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.7629, 2.5797e-01, -2.4842e-01, 2.4506e-01, -1.9676e-01, 9.0998e-02, -2.7615e-02),
    2: (-25.124, -1.0445e-01, 1.2139e-01, -3.7721e-02, -5.6591e-02, -1.4955e-02, 3.0143e-02),
    4: (74.069, -1.8005e-02, 1.5921e-01, 6.0584e-01, -2.5947e+00, 3.8029e+00, -2.0394e+00),
    5: (-0.38162, 1.3437e-01, 9.1286e-02, 1.3196e+00, -5.0209e+00, 9.3786e+00, -6.3249e+00),
    6: (42.135, -1.4116e-01, 3.1641e-01, -3.2858e-01, 7.7844e-01, -5.2987e-01, 0.0),
    7: (-0.85557, -3.7216e-01, 1.4544e+00, -3.6284e+00, 4.8627e+00, -2.4732e+00, 0.0),
    8: (-35.909, -1.5753e-01, 1.1407e+00, -2.7407e+00, 1.7384e+00, 1.6774e+00, -1.8366e+00),
    9: (89.505, 1.5497e-01, 1.8664e-01, -9.4356e-01, 1.1951e+00, -6.7148e-01, 1.4429e-01),
    10: (-33.999, -2.152e-01, 1.636e-01, -5.4648e-02, 1.2459e-03, -1.8169e-03, 1.1843e-03),
    11: (-0.88137, -9.7645e-02, 2.4152e-02, 1.1993e-02, -9.9641e-03, 1.8807e-03, -9.6556e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-12")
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
