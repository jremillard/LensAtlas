"""US8605367B2/table-22: miniature camera lens, 5 elements, 1.78 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.78 / 2.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.055, None),  # 1: stop
    (0.81969, 0.322, (1.544, 55.9)),
    (-4.3018, 0.051, None),
    (-19.7412, 0.2, (1.64, 23.3)),
    (1.60742, 0.135, None),  # 5
    (-41.6667, 0.18, (1.544, 55.9)),
    (9.7943, 0.084, None),
    (-2.60295, 0.328, (1.544, 55.9)),
    (-0.45668, 0.052, None),
    (-9.3458, 0.302, (1.544, 55.9)),  # 10
    (0.50933, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.137, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.856088, 8.36381e-02, -1.1649e+00, 3.81952e+00, -8.76283e+01, -2.53399e+00, 0.0, 0.0),
    3: (-2.98357, -8.14247e-01, -6.72879e+00, 2.33087e+01, -9.84435e+01, 1.56329e+02, 0.0, 0.0),
    4: (-90.0, -9.45574e-01, -4.45859e+00, 6.26199e+00, 7.21687e+01, 4.80669e+00, 0.0, 0.0),
    5: (1.0, -1.67166e-01, -1.82992e+00, 1.24372e+01, -2.15819e+01, 4.78919e+01, 0.0, 0.0),
    6: (-1.0, -8.85519e-01, -7.67036e-01, 6.3163e+00, -4.68362e+00, -1.56873e+01, 0.0, 0.0),
    7: (-2.46493, -6.29073e-01, -5.39209e-01, -1.53076e-01, 5.75679e+00, 2.0713e+01, 0.0, 0.0),
    8: (18.0048, 2.51642e-01, -7.00428e-01, 4.19249e+01, -3.89287e+02, 1.70638e+03, -3.77773e+03, 3.34556e+03),
    9: (-2.95795, -4.4631e-01, 1.36385e+00, 1.84093e+01, -4.66376e+01, -3.1336e+01, 1.78128e+02, -1.36712e+02),
    10: (-90.0, -1.77114e+00, 7.61051e+00, -1.8083e+01, 2.80449e+01, -2.74345e+01, 1.5419e+01, -4.10329e+00),
    11: (-6.15244, -1.19397e+00, 3.68314e+00, -8.42979e+00, 1.27384e+01, -1.21457e+01, 6.4851e+00, -1.46883e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605367B2/table-22")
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
