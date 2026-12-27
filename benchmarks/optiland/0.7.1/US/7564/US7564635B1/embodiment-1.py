"""US7564635B1/embodiment-1: miniature camera lens, 3 elements, 2.62 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.62 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.097, None),  # 1: stop
    (1.15742, 0.324, (1.544, 55.9)),
    (3.4287, 0.845, None),
    (-0.54216, 0.3, (1.544, 55.9)),
    (-0.63719, 0.05, None),  # 5
    (1.3683, 0.625, (1.544, 55.9)),
    (1.45676, 0.25, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.05, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.181882, 8.60233e-02, -1.50472e-02, 4.7595e-01, 0.0, 0.0),
    3: (36.0023, 5.25618e-03, -5.02195e-01, 2.79215e+00, -7.90842e+00, -8.56322e+00),
    4: (-0.610384, 4.00551e-01, 4.7588e-01, -4.4356e+00, 8.16882e+00, 0.0),
    5: (-0.924869, -6.63351e-02, 2.30581e-01, 5.25284e-01, 5.46476e-01, -8.42492e-01),
    6: (-7.88241, -1.03925e-01, 9.66128e-02, -4.34932e-02, 1.44641e-03, 1.80807e-03),
    7: (-6.45929, -1.87211e-01, 1.10788e-01, -4.33451e-02, 6.10503e-03, -3.48397e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7564635B1/embodiment-1")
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
