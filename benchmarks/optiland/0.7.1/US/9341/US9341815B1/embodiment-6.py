"""US9341815B1/embodiment-6: miniature camera lens, 3 elements, 2.36 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.36 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.276, 0.8, (1.528, 55.7)),  # 1
    (-7.535, 0.064, None),
    (INF, 0.345, None),  # 3: stop
    (-1.1, 0.532, (1.57, 30.2)),
    (-0.52, 0.035, None),  # 5
    (100.0, 0.3, (1.57, 30.2)),
    (0.634, 0.4, None),
    (INF, 0.21, (1.511, 64.2)),
    (INF, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2736, -6.0697e-02, -2.937e-02, 1.1158e-02, -3.1127e-01, 1.6998e-01, 0.0, 0.0),
    2: (-30.888, -1.6673e-01, -4.2436e-01, 4.4085e+00, -1.8216e+01, 2.5523e+01, 0.0, 0.0),
    4: (-16.143, -1.5035e+00, -1.1983e+00, 8.8482e+01, -9.2533e+02, 4.2192e+03, -6.8951e+03, 0.0),
    5: (-3.543, -2.6114e+00, 1.5854e+01, -6.0385e+01, 1.1103e+02, -6.1956e+01, -8.1954e+00, 0.0),
    6: (-90.0, -4.2127e+00, 2.7669e+01, -1.2553e+02, 3.5714e+02, -6.2695e+02, 6.3024e+02, -2.7181e+02),
    7: (-9.5265, -1.2889e+00, 4.3185e+00, -1.1116e+01, 1.8305e+01, -1.8515e+01, 1.0379e+01, -2.4318e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341815B1/embodiment-6")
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
