"""US9341815B1/embodiment-1: miniature camera lens, 3 elements, 2.12 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.12 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.019, 0.694, (1.53, 55.8)),  # 1
    (-4.848, -0.005, None),
    (INF, 0.174, None),  # 3: stop
    (-0.988, 0.811, (1.583, 30.2)),
    (-0.407, 0.035, None),  # 5
    (-1.429, 0.343, (1.639, 23.5)),
    (0.751, 0.3, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.18008, 1.0496e-02, -9.9601e-02, -1.6964e-01, -9.5771e-01, -2.1512e+00, 0.0, 0.0),
    2: (88.866, -3.3477e-01, -2.4522e+00, 1.9039e-01, 1.7486e+01, 7.7858e+02, 0.0, 0.0),
    4: (-0.46646, -1.249e+00, 1.4456e+00, -9.9431e+00, -4.8123e+02, 4.2192e+03, -6.8951e+03, 0.0),
    5: (-4.1456, -3.2062e+00, 1.6991e+01, -5.9613e+01, 1.0329e+02, -7.8105e+01, 4.0469e+01, 0.0),
    6: (-84.382, -4.3189e+00, 3.2435e+01, -1.9177e+02, 7.6004e+02, -1.9307e+03, 2.7528e+03, -1.6232e+03),
    7: (-14.82, -9.54e-01, 2.6419e+00, -5.9709e+00, 8.5857e+00, -7.5425e+00, 3.5833e+00, -6.4767e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341815B1/embodiment-1")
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
