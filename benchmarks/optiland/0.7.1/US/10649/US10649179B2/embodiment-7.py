"""US10649179B2/embodiment-7: wide-angle lens, 6 elements, 2.26 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.26 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.391, 0.407, (1.545, 56)),  # 1
    (1.371, 0.272, None),
    (1.035, 0.366, (1.544, 55.9)),
    (2.089, 0.323, None),
    (INF, 0.035, None),  # 5: stop
    (5.594, 0.595, (1.544, 55.9)),
    (-1.767, 0.25, None),
    (33.623, 0.849, (1.544, 55.9)),
    (-1.215, 0.125, None),
    (-0.62, 0.396, (1.66, 20.4)),  # 10
    (-1.203, 0.124, None),
    (1.284, 0.639, (1.544, 55.9)),
    (1.203, 0.75, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.42, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.56826, 9.3899e-02, -3.9778e-02, 1.4389e-02, -3.3355e-03, 4.4882e-04, -2.467e-05, 0.0),
    2: (-0.3594, -1.0805e-01, 1.5211e-01, -1.42e-01, 6.9825e-02, -1.5129e-02, 0.0, 0.0),
    3: (-7.2456, 5.7017e-01, -1.2912e+00, 2.3374e+00, -2.3887e+00, 8.7873e-01, 0.0, 0.0),
    4: (-8.3313, 3.6665e-01, -4.2109e-01, 2.6294e+00, -5.3765e+00, 5.2599e+00, 0.0, 0.0),
    6: (-11.631, 1.152e-02, 1.0624e-01, -5.3765e-01, 1.0823e+00, -7.8266e-01, 0.0, 0.0),
    7: (-5.8671, -2.5653e-01, 1.4694e-02, -4.7381e-02, -8.2475e-02, 7.2483e-02, 0.0, 0.0),
    8: (-12.244, -1.0405e-01, 4.233e-02, -1.6955e-01, 9.3788e-02, -7.5502e-02, 0.0, 0.0),
    9: (-1.0555, -7.2149e-02, 6.07e-01, -1.5376e+00, 1.4797e+00, -6.6179e-01, 1.211e-01, 0.0),
    10: (-2.579, 3.1426e-02, 2.7171e-01, -8.7025e-01, 7.4126e-01, -2.0404e-01, 0.0, 0.0),
    11: (-6.0974, 2.5724e-02, 4.538e-02, -3.2678e-02, 9.4117e-03, -4.9656e-04, -3.9166e-04, 6.7004e-05),
    12: (-1.4971, -2.8009e-01, 1.1712e-01, -3.9128e-02, 9.7782e-03, -1.3638e-03, 7.6227e-05, 0.0),
    13: (-1.6803, -1.7559e-01, 7.3294e-02, -2.171e-02, 4.0404e-03, -4.376e-04, 2.0446e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10649179B2/embodiment-7")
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
