"""US9036277B2/example-5: wide-angle lens, 5 elements, 2.7 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.7 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.169, 0.6, (1.535, 56.1)),  # 1
    (3.791, 0.85, None),
    (4.328, 0.6, (1.535, 56.1)),
    (1.815, 2.284, None),
    (4.078, 1.336, (1.535, 56.1)),  # 5
    (-3.905, 0.948, None),  # 6: stop
    (3.397, 1.198, (1.535, 56.1)),
    (-1.789, 0.069, None),
    (-1.687, 0.349, (1.634, 23.9)),
    (-66.371, 0.7, None),  # 10
    (INF, 0.7, (1.517, 64.1)),
    (INF, 1.932, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -7.831e-04, 5.038e-05),
    2: (0.0, 1.056e-02, 6.703e-04),
    3: (0.0, -4.545e-02, 3.313e-03),
    4: (0.0, -7.999e-02, 6.665e-03),
    5: (0.0, -1.669e-02, -3.93e-03),
    6: (0.0, -2.475e-02, 1.566e-03),
    7: (0.0, -2.968e-02, -4.23e-03),
    8: (0.0, 1.775e-02, 3.028e-03),
    9: (0.0, 5.003e-02, -6.319e-05),
    10: (0.0, 1.433e-02, -7.012e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9036277B2/example-5")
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
