"""US8390940B2/embodiment-8: miniature camera lens, 6 elements, 2.92 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.92 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.125, None),  # 1: stop
    (1.23385, 0.34, (1.544, 55.9)),
    (34.8029, 0.063, None),
    (-19.5198, 0.287, (1.544, 55.9)),
    (-4.9689, 0.131, None),  # 5
    (-2.66086, 0.2, (1.64, 23.3)),
    (4.7458, 0.105, None),
    (3.2845, 0.242, (1.64, 23.3)),
    (4.5257, 0.181, None),
    (-3.7072, 0.503, (1.544, 55.9)),  # 10
    (-0.77492, 0.166, None),
    (-46.2835, 0.352, (1.544, 55.9)),
    (0.86058, 0.483, None),
    (INF, 0.242, (1.517, 64.2)),
    (INF, 0.248, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.675853, 2.64406e-02, -7.05973e-02, 7.11239e-02, -2.85165e-01, -5.59245e-01, 0.0, 0.0),
    3: (-2855.66, -1.10132e-02, -3.66303e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-16.5407, -5.81181e-03, 3.32637e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.813513, -1.70712e-01, -4.69232e-01, 5.19047e-01, -1.24795e+00, 1.39847e+00, 0.0, 0.0),
    6: (-10.2594, -2.18872e-01, -6.69545e-01, 3.75061e-01, 6.73119e-01, 9.09258e-01, 0.0, 0.0),
    7: (35.2836, -4.02672e-03, -1.86248e-01, 1.56966e-01, -2.93286e-01, 3.3943e-01, 0.0, 0.0),
    8: (-88.6008, -5.12809e-02, -6.44124e-02, 1.342e-01, -8.03097e-02, -4.60849e-01, 0.0, 0.0),
    9: (-223.461, -1.35298e-01, -7.07064e-02, 3.34339e-02, 7.93163e-02, 3.04743e-02, 0.0, 0.0),
    10: (16.5177, -4.17692e-02, -5.55749e-02, 1.47891e+00, -5.37126e+00, 9.05826e+00, -7.63061e+00, 2.60899e+00),
    11: (-3.51063, -1.46116e-01, 1.05681e-01, 6.57285e-01, -6.29942e-01, -1.61059e-01, 3.62914e-01, -1.1029e-01),
    12: (1.0, -4.70411e-01, 7.19771e-01, -6.40101e-01, 3.83452e-01, -1.46139e-01, 3.14937e-02, -2.92711e-03),
    13: (-7.10939, -2.96714e-01, 3.44684e-01, -3.03202e-01, 1.75722e-01, -6.42204e-02, 1.31625e-02, -1.1369e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8390940B2/embodiment-8")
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
