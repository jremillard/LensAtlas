"""US8514501B2/table-12: miniature camera lens, 5 elements, 3.42 mm, f/2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.42 / 2.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.189, None),  # 1: stop
    (1.16197, 0.518, (1.544, 55.9)),
    (11.9617, 0.121, None),
    (-3.4929, 0.25, (1.65, 21.4)),
    (-62.8931, 0.3, None),  # 5
    (-35.9195, 0.25, (1.607, 26.6)),
    (7.5506, 0.17, None),
    (-4.1525, 0.844, (1.544, 55.9)),
    (-0.76137, 0.185, None),
    (-4.8072, 0.275, (1.53, 55.8)),  # 10
    (0.98598, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.356, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.96593, 4.7964e-01, -5.57487e-01, 5.79544e-01, 5.42462e-01, -1.96152e+00, 8.48315e-01, 0.0),
    3: (0.528409, -6.94065e-02, 7.43731e-02, -6.67971e-01, 1.54704e+00, -3.5122e+00, 1.37165e+00, 0.0),
    4: (1.0, -4.65316e-03, 1.98356e-01, -1.21979e-01, -2.14237e+00, 5.09299e+00, -5.13076e+00, 0.0),
    5: (-1.0, 1.51651e-02, 3.53877e-01, -7.91143e-01, 1.49831e+00, -2.69125e+00, 2.57513e+00, 0.0),
    6: (-10.7438, -6.53438e-01, 5.41681e-01, -1.83619e+00, 1.53323e+00, -6.46067e-01, 0.0, 0.0),
    7: (-1.0, -6.23049e-01, 1.25e+00, -3.62934e+00, 7.33179e+00, -9.43956e+00, 7.25566e+00, -2.27229e+00),
    8: (0.664001, -2.16103e-01, 5.8543e-01, -1.1594e+00, 1.47629e+00, -9.73173e-01, 2.42983e-01, 0.0),
    9: (-3.90091, -2.91573e-01, 3.59912e-01, -3.83319e-01, 2.65151e-01, -7.53348e-02, 0.0, 0.0),
    10: (0.0, -2.47533e-01, 1.08504e-01, -2.39805e-02, -2.78605e-02, 2.72152e-02, -5.80568e-03, 0.0),
    11: (-8.51691, -2.14656e-01, 1.43688e-01, -8.20848e-02, 2.9605e-02, -6.12379e-03, 5.74411e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514501B2/table-12")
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
