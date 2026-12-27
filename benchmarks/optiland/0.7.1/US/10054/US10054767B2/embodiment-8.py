"""US10054767B2/embodiment-8: miniature camera lens, 6 elements, 5.667 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.667 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.365, None),  # 1: stop
    (2.591880817, 0.845, (1.544, 55.96)),
    (11.05720635, 0.0, None),
    (INF, 0.513, None),
    (-4.381758749, 0.325, (1.642, 22.46)),  # 5
    (-22.38377039, 0.23, None),
    (2.908343516, 0.325, (1.642, 22.46)),
    (2.457683673, 0.088, None),
    (2.868547627, 0.831, (1.544, 55.96)),
    (19.78870206, 0.485, None),  # 10
    (-4.194458806, 0.963, (1.636, 23.89)),
    (-2.088985307, 0.14, None),
    (6.786054081, 0.935, (1.642, 22.46)),
    (1.77395462, 0.371, None),
    (INF, 0.269, (1.517, 64.13)),  # 15
    (INF, 1.081, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-4.250043, 2.919507e-02, -7.660275e-03, 3.87866e-03, -2.177592e-03, 5.58556e-04, -3.060913e-05, -2.09307e-05, 2.758492e-02),
    3: (-11.4, -1.120451e-02, -5.061038e-03, 5.099624e-03, -5.176256e-03, 2.74384e-03, -8.109357e-04, 9.448891e-05, 0.0),
    5: (-2.312391, 8.216037e-04, -2.983621e-02, 5.239919e-02, -4.298628e-02, 1.993328e-02, -5.001144e-03, 5.21072e-04, 0.0),
    6: (-13.18308, -1.964981e-03, -5.268312e-02, 8.340364e-02, -6.362338e-02, 2.758541e-02, -6.554065e-03, 6.453541e-04, 0.0),
    7: (0.4857524, -3.526899e-02, -4.381936e-02, 3.343078e-02, -2.402621e-02, 1.056077e-02, -2.738716e-03, 3.320981e-04, 0.0),
    8: (-2.55244, -6.507124e-02, 2.096577e-02, -1.950739e-02, 5.685915e-03, 3.190679e-04, -5.270405e-04, 9.949121e-05, 0.0),
    9: (-7.852248, -4.947003e-02, 2.221682e-02, -9.547535e-04, -4.109296e-03, 2.095722e-03, -4.910795e-04, 4.485559e-05, 0.0),
    10: (0.2650002, -6.238639e-03, -2.383625e-02, 8.907805e-03, 4.362158e-03, -3.483493e-03, 7.744739e-04, -5.944149e-05, 0.0),
    11: (2.655216, 5.701781e-02, -6.028441e-02, 1.486966e-02, 5.46944e-03, -3.450703e-03, 6.548178e-04, -4.416567e-05, 0.0),
    12: (-12.05439, -4.417265e-02, -1.326982e-02, 1.353832e-02, -4.16943e-03, 7.867468e-04, -8.829804e-05, 3.993121e-06, 0.0),
    13: (-0.9580774, -2.496909e-02, -9.102789e-02, 7.319411e-02, -2.76354e-02, 5.775219e-03, -6.446209e-04, 2.981003e-05, 0.0),
    14: (-3.510269, -6.965547e-02, 1.98636e-02, -3.501119e-03, 3.500147e-04, -1.702447e-05, 9.779107e-08, 1.565012e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10054767B2/embodiment-8")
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
