"""US12710621B2/embodiment-4: miniature camera lens, 4 elements, 2.01 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.01 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.131, None),  # 1: stop
    (0.7611, 0.288, (1.534, 56)),
    (2.017, 0.069, None),
    (INF, 0.101, None),
    (-2.6661, 0.168, (1.669, 19.5)),  # 5
    (-7.6322, 0.1, None),
    (-1.8767, 0.254, (1.544, 56)),
    (-0.8468, 0.216, None),
    (INF, 0.526, None),
    (3.2141, 0.221, (1.534, 56)),  # 10
    (0.7456, 0.379, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0498793, -2.40149305e-01, 1.34812621e+01, -2.78076513e+02, 3.24402429e+03, -2.15175434e+04, 7.75334908e+04, -1.28613118e+05, 4.92198445e+04, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.52952, -3.35142683e-01, 1.72635617e+01, -6.02286443e+02, 1.13087544e+04, -1.27213268e+05, 8.32034977e+05, -2.92502444e+06, 4.25337229e+06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (6.15286, -1.89841574e+00, 5.2556544e+01, -2.40097866e+03, 6.72057094e+04, -1.20365901e+06, 1.39057417e+07, -1.02894663e+08, 4.69880171e+08, -1.20343143e+09, 1.31976243e+09, 0.0, 0.0, 0.0),
    6: (99.0, -5.74195367e-01, -1.15450026e+01, 4.88227497e+02, -1.14822995e+04, 1.71469818e+05, -1.68034466e+06, 1.09382931e+07, -4.67084579e+07, 1.25305801e+08, -1.90797758e+08, 1.25262683e+08, 0.0, 0.0),
    7: (2.28824, -2.33838042e-02, -1.00070618e+01, 2.82119912e+02, -4.40267807e+03, 4.49313251e+04, -3.02736938e+05, 1.36737509e+06, -4.1167626e+06, 7.92032174e+06, -8.77667143e+06, 4.24143384e+06, 0.0, 0.0),
    8: (-0.892379, -4.88132452e-01, 1.16653946e+01, -1.81547483e+02, 1.91899519e+03, -1.33601598e+04, 6.41732225e+04, -2.14478832e+05, 5.06879012e+05, -8.79908782e+05, 1.17123728e+06, -1.18146023e+06, 7.89816497e+05, -2.4914809e+05),
    10: (-16.6073, -2.11446143e+00, 5.26233344e+00, -9.74753343e+00, 1.28238332e+01, -1.01807519e+01, 3.39183745e+00, 1.58118526e+00, -2.39616769e+00, 1.26128733e+00, -3.60722211e-01, 5.56180502e-02, -3.63240806e-03, 0.0),
    11: (-1.01245, -2.39016521e+00, 6.7772475e+00, -1.59734424e+01, 2.87349736e+01, -3.84654574e+01, 3.78436829e+01, -2.71775392e+01, 1.41353144e+01, -5.24511947e+00, 1.3493586e+00, -2.28105916e-01, 2.27420831e-02, -1.01151344e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12710621B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
