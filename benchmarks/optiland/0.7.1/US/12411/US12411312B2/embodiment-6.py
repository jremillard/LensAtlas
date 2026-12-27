"""US12411312B2/embodiment-6: miniature camera lens, 2 elements, 1.35 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.35 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.235, None),  # 1: stop
    (0.5583, 0.583, (1.641, 19.452)),
    (1.0728, 0.128, None),
    (INF, 0.106, None),
    (-2.8866, 0.513, (1.655, 18.4)),  # 5
    (-3.4282, 0.254, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.99078, 1.38126e+00, -3.02012e+00, 9.10826e+01, -1.231e+03, 9.60482e+03, -4.1857e+04, 9.59338e+04, -8.84676e+04, 0.0),
    3: (-9.35699, 3.69062e+00, -1.54735e+02, 7.05912e+03, -1.79177e+05, 2.65171e+06, -2.23561e+07, 9.82159e+07, -1.68629e+08, 0.0),
    5: (-67.0, 3.80224e+00, -6.38466e+02, 3.39345e+04, -1.07337e+06, 2.07423e+07, -2.46772e+08, 1.74626e+09, -6.64911e+09, 1.02061e+10),
    6: (9.11009, 3.49106e-01, -2.10078e+01, 3.03497e+02, -2.9451e+03, 1.74282e+04, -6.3115e+04, 1.35236e+05, -1.5556e+05, 7.22252e+04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12411312B2/embodiment-6")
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
