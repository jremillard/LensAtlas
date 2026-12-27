"""US8576496B2/embodiment-2: miniature camera lens, 2 elements, 2.83 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.83 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.046, None),  # 1: stop
    (1.387, 0.936, (1.544, 55.9)),
    (-9.389, 0.593, None),
    (-12.545, 0.97, (1.64, 23.3)),
    (2.885, 0.3, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.274, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.26563, -1.7013e-01, 1.5627e+00, -1.0738e+01, 3.4784e+01, -4.4782e+01, 0.0),
    3: (-12.399, -2.2112e-01, 1.3543e-01, -1.2331e+00, 1.9147e+00, -1.5103e+00, 0.0),
    4: (-1.0, -4.7809e-01, -1.2269e+00, 9.8278e+00, -4.5732e+01, 9.7114e+01, -8.8882e+01),
    5: (-6.0659, -2.1278e-01, 1.7376e-01, -1.9434e-01, 1.369e-01, -5.6533e-02, 9.9562e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576496B2/embodiment-2")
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
