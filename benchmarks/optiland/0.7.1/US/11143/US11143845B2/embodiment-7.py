"""US11143845B2/embodiment-7: miniature camera lens, 7 elements, 6.01 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.01 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.669, None),  # 1: stop
    (1.777, 0.831, (1.545, 56.1)),
    (4.208, 0.232, None),
    (28.377, 0.28, (1.669, 19.4)),
    (4.838, 0.189, None),  # 5
    (INF, -0.111, None),
    (3.39, 0.494, (1.544, 56)),
    (11.483, 0.339, None),
    (27.836, 0.35, (1.669, 19.4)),
    (16.893, 0.471, None),  # 10
    (20.637, 0.36, (1.544, 56)),
    (53.023, 0.61, None),
    (-8.103, 0.681, (1.669, 19.4)),
    (-6.126, 0.265, None),
    (-2.763, 0.4, (1.534, 55.9)),  # 15
    (33.333, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.2509, -1.4633e-02, 3.2438e-02, -6.2657e-02, 6.4632e-02, -3.8711e-02, 1.2289e-02, -1.631e-03, 0.0, 0.0),
    3: (6.4379, -1.467e-04, 3.8449e-03, -4.5835e-03, 3.5219e-04, -1.0747e-03, 2.1159e-03, 0.0, 0.0, 0.0),
    4: (89.049, 2.8555e-03, 3.4341e-02, -4.8109e-02, 3.1659e-02, -5.2954e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-30.467, -2.2302e-02, 1.5536e-01, -3.0238e-01, 3.9617e-01, -3.2853e-01, 1.675e-01, -3.7378e-02, 0.0, 0.0),
    7: (0.0, -7.2778e-02, 6.6301e-02, 8.0808e-05, -1.0631e-01, 1.2604e-01, -5.2718e-02, 7.0722e-03, 0.0, 0.0),
    8: (0.0, -4.4746e-02, 2.5119e-02, -3.5872e-02, 1.93e-02, -8.5145e-03, 2.2072e-03, -3.9368e-05, 0.0, 0.0),
    9: (-90.0, -7.1975e-02, -1.5729e-01, 4.1334e-01, -6.0188e-01, 4.5589e-01, -1.7742e-01, 2.7317e-02, 0.0, 0.0),
    10: (-1.0, -7.7157e-02, -3.9702e-02, 9.0102e-02, -9.2233e-02, 4.5768e-02, -9.874e-03, 7.3952e-04, 0.0, 0.0),
    11: (-1.0, -3.5818e-02, -7.0755e-02, 6.2381e-02, -2.9665e-02, 6.8029e-03, -5.9656e-04, 7.3306e-06, 0.0, 0.0),
    12: (-90.0, -3.3179e-03, -5.868e-02, 4.3395e-02, -1.461e-02, 2.6066e-03, -2.3657e-04, 8.3698e-06, 0.0, 0.0),
    13: (-1.0, -1.965e-02, -1.435e-02, -1.4162e-04, 2.8912e-03, -8.891e-04, 1.2416e-04, -9.1655e-06, 3.365e-07, -4.5755e-09),
    14: (-15.765, -3.9277e-03, -2.5491e-02, 1.1483e-02, -3.1232e-03, 6.3025e-04, -8.9967e-05, 8.3295e-06, -4.3957e-07, 9.7925e-09),
    15: (-1.7383, -1.8315e-03, -1.0294e-02, 6.729e-03, -1.7027e-03, 2.3953e-04, -2.0456e-05, 1.0573e-06, -3.041e-08, 3.7216e-10),
    16: (-6.3293, -3.8826e-02, 1.531e-02, -4.4602e-03, 8.8299e-04, -1.2046e-04, 1.1103e-05, -6.5616e-07, 2.2323e-08, -3.3005e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11143845B2/embodiment-7")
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
