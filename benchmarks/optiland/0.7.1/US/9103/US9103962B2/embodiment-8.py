"""US9103962B2/embodiment-8: wide-angle lens, 6 elements, 2.26 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.26 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.334, 0.8, (1.53, 55.8)),  # 1
    (2.346, 2.066, None),
    (-2.024, 0.5, (1.543, 56.5)),
    (-1.925, 0.466, None),
    (38.978, 0.747, (1.53, 55.8)),  # 5
    (-3.181, -0.106, None),
    (INF, 0.961, None),  # 7: stop
    (15.711, 0.825, (1.622, 53.2)),
    (-2.752, 0.564, None),
    (-1.272, 0.5, (1.65, 21.4)),  # 10
    (-10.028, 0.1, None),
    (1.943, 1.156, (1.53, 55.8)),
    (-6.779, 0.45, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.965, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (10.0, 2.399e-02, -4.4211e-03, 6.0409e-04, -6.0862e-05, 4.1886e-06, -1.6226e-07, 2.7016e-09),
    2: (-0.71166, 3.6548e-02, 5.7988e-03, -5.2099e-03, 2.067e-03, -5.2195e-04, 6.6461e-05, -3.5687e-06),
    3: (-3.1819, -5.9069e-04, 1.623e-02, -1.508e-02, 5.9204e-03, -1.16e-03, 1.1188e-04, -4.1515e-06),
    4: (-6.966, -2.3351e-03, 3.315e-02, -2.3868e-02, 9.4665e-03, -2.1016e-03, 2.7652e-04, -1.8427e-05),
    5: (-72.799, 6.8851e-02, -4.98e-02, 2.5749e-02, -1.0921e-02, 3.0943e-03, -4.9383e-04, 4.8528e-05),
    6: (-49.854, -1.2637e-01, 1.4069e-01, -1.1662e-01, 6.1544e-02, -1.922e-02, 3.2711e-03, -1.3128e-04),
    10: (-5.9999, -4.7753e-03, -3.6648e-02, 4.8991e-02, -3.9699e-02, 1.8126e-02, -4.2945e-03, 4.1361e-04),
    11: (-30.0, 6.5712e-02, -4.3012e-02, 2.8514e-02, -1.4035e-02, 4.4318e-03, -7.6293e-04, 5.3911e-05),
    12: (-13.72, -1.3541e-02, 6.6204e-03, -3.0431e-03, 6.6507e-04, -3.3237e-06, -1.4938e-05, 1.2356e-06),
    13: (-0.86402, -1.9609e-02, 1.2702e-02, -6.7359e-03, 2.3591e-03, -5.2337e-04, 6.8163e-05, -3.8474e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9103962B2/embodiment-8")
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
