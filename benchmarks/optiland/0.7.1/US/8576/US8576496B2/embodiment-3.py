"""US8576496B2/embodiment-3: miniature camera lens, 2 elements, 2.66 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.66 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.035, None),  # 1: stop
    (1.419, 0.969, (1.53, 55.8)),
    (-5.019, 0.531, None),
    (-23.855, 0.969, (1.65, 21.4)),
    (2.656, 0.3, None),  # 5
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.319, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.94314, -2.1873e-01, 2.0201e+00, -1.1907e+01, 3.4829e+01, -4.4782e+01, 0.0),
    3: (9.0, -2.8455e-01, 2.74e-01, -1.6869e+00, 2.3206e+00, -1.5103e+00, 0.0),
    4: (-1.0, -5.1751e-01, -1.2069e+00, 9.8236e+00, -4.6053e+01, 9.7114e+01, -8.8882e+01),
    5: (-3.5363, -2.2062e-01, 1.6812e-01, -1.8745e-01, 1.3442e-01, -5.6192e-02, 9.8826e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576496B2/embodiment-3")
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
