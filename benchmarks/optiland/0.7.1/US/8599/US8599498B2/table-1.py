"""US8599498B2/table-1: miniature camera lens, 5 elements, 4.78 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.78 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.203828, 0.706, (1.535, 56.3)),  # 1
    (31.331598, 0.07, None),
    (1.575561, 0.3, (1.633, 23.4)),
    (0.890856, 0.348, None),
    (INF, 0.07, None),  # 5: stop
    (66.628969, 0.968, (1.535, 56.3)),
    (-1.786499, 0.509, None),
    (4.388489, 0.37, (1.633, 23.4)),
    (4.274937, 0.721, None),
    (-2.513132, 0.547, (1.535, 56.3)),  # 10
    (-11.066002, 0.405, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.681, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.681086, -1.01218e-02, -7.13779e-03, 1.86517e-03, 2.5371e-04, -2.32282e-04, 0.0, 0.0),
    2: (-31.6681, -5.50419e-04, 5.83197e-03, -7.80844e-03, 2.12627e-03, -2.13953e-04, 0.0, 0.0),
    3: (-0.187112, -7.24541e-02, 6.33101e-02, -4.78058e-02, 6.31701e-03, -1.32038e-02, 0.0, 0.0),
    4: (-0.0219571, -1.55045e-01, 2.16154e-02, 7.19784e-03, -1.32792e-01, 8.10358e-02, 0.0, 0.0),
    6: (120.0, -1.91673e-02, -2.39311e-01, 9.41683e-01, -1.92252e+00, 1.53268e+00, 0.0, 0.0),
    7: (-1.07655, -1.5714e-01, -2.17454e-02, 7.66613e-02, -1.28179e-01, 2.89633e-02, 0.0, 0.0),
    8: (-57.3216, -1.15887e-01, -6.73354e-02, 7.92935e-02, -1.92935e-02, -1.69411e-02, 7.05214e-03, 0.0),
    9: (2.81429, -1.01651e-01, -3.10697e-02, 7.12996e-02, -4.41509e-02, 1.24805e-02, -1.39444e-03, -6.40712e-06),
    10: (0.0650563, 3.70497e-03, -9.8445e-03, 7.54775e-03, -1.44987e-03, 9.00981e-05, 1.95454e-05, 0.0),
    11: (13.6806, -5.10187e-02, 2.87925e-03, -1.13492e-03, 2.36065e-04, -3.62441e-05, -9.46202e-06, 4.49099e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8599498B2/table-1")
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
