"""US9304295B2/embodiment-5: miniature camera lens, 6 elements, 6.19 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.19 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.368, 0.328, (1.632, 23.4)),  # 1
    (3.643, 0.127, None),
    (INF, 0.06, None),  # 3: stop
    (2.334, 0.719, (1.544, 55.9)),
    (3.907, 0.248, None),  # 5
    (4.225, 0.617, (1.544, 55.9)),
    (-14.286, 0.376, None),
    (-3.204, 0.8, (1.639, 23.5)),
    (-7.114, 0.136, None),
    (2.329, 0.309, (1.607, 26.6)),  # 10
    (2.701, 1.411, None),
    (3.399, 1.182, (1.535, 56.3)),
    (2.384, 0.85, None),
    (INF, 0.34, (1.517, 64.2)),
    (INF, 0.607, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-40.258, -9.4671e-03, 8.691e-03, -1.0987e-02, 4.0272e-03, -5.5758e-04, 0.0, 0.0),
    2: (-6.3075, -7.7149e-02, 7.7457e-02, -5.6914e-02, 2.0907e-02, -3.1287e-03, 0.0, 0.0),
    4: (0.053181, -7.5476e-02, 6.2194e-02, -4.0655e-02, 1.5611e-02, -3.4306e-03, 2.8804e-04, 0.0),
    5: (3.6606, -5.9034e-02, 4.8354e-03, 5.2589e-03, -6.4035e-03, 1.8702e-03, -2.2329e-04, 0.0),
    6: (1.9576, -3.758e-02, -1.6329e-03, 1.1483e-03, -3.1733e-04, -5.7809e-04, 1.5718e-04, 0.0),
    7: (-10.0, -2.1748e-02, 1.3639e-03, 2.7872e-03, -1.1049e-03, -1.6904e-05, 3.1518e-05, 0.0),
    8: (-0.53943, -3.0002e-02, 7.7291e-03, 9.9562e-03, -6.988e-03, 1.7653e-03, -1.5138e-04, 0.0),
    9: (-10.0, -4.5704e-02, 2.3201e-02, -5.4107e-03, 8.0519e-04, -1.0879e-04, 1.617e-05, 0.0),
    10: (-7.0257, 2.7201e-02, -1.2614e-02, 2.3107e-03, -2.4106e-04, -3.9954e-06, 1.8502e-06, 0.0),
    11: (-9.7311, 4.9394e-02, -2.5767e-02, 7.3524e-03, -1.4549e-03, 1.7676e-04, -1.16e-05, 3.1352e-07),
    12: (-9.9837, -2.0858e-02, -7.9505e-05, 2.9124e-04, -7.4072e-05, 8.3864e-06, -1.9618e-07, -1.4022e-08),
    13: (-0.92381, -4.3825e-02, 7.1994e-03, -1.056e-03, 1.0766e-04, -7.0825e-06, 2.6614e-07, -4.3157e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9304295B2/embodiment-5")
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
