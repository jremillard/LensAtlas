"""US11774728B2/embodiment-4: wide-angle lens, 7 elements, 3.54 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.54 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.7195, 0.298, (1.639, 23.5)),  # 1
    (-4.0345, 0.474, None),
    (INF, -0.256, None),  # 3: stop
    (2.234, 0.325, (1.639, 23.5)),
    (2.7322, 0.244, None),  # 5
    (5.6394, 0.25, (1.669, 19.5)),
    (3.9698, 0.099, None),
    (INF, -0.067, None),
    (5.5041, 0.727, (1.544, 56)),
    (-4.8074, 0.158, None),  # 10
    (-197.3303, 0.31, (1.669, 19.5)),
    (11.1577, -0.225, None),
    (INF, 0.698, None),
    (-3.2291, 0.855, (1.544, 56)),
    (-1.0679, 0.383, None),  # 15
    (3.3875, 0.528, (1.545, 56.1)),
    (1.05, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.29, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (0.0, 1.49938914e-01, -7.58311979e-02, 4.99635795e-02, -2.75154127e-02, 1.06916562e-02, -2.44009967e-03, 2.37274141e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-5.96768, 2.1861061e-01, -1.87834109e-01, 2.31788986e-01, -2.17987996e-01, 1.36680668e-01, -4.81301872e-02, 7.04860336e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.53996, 5.5382588e-02, -1.41930559e-01, 2.60589281e-01, -2.90451471e-01, 2.00377343e-01, -5.7741755e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.45611193e-02, 2.55975444e-02, 7.05388372e-02, -6.53768692e-02, 5.65594356e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -7.16389533e-02, 3.37828593e-02, -2.07578396e-01, 7.66523037e-01, -1.3467382e+00, 1.16289297e+00, -3.98297545e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.19819392e-02, -2.03711722e-01, 3.77339481e-01, -4.2850232e-01, 2.90088301e-01, -8.52155897e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 6.96820848e-02, -2.10195574e-01, 3.04614738e-01, -2.88928028e-01, 1.75976268e-01, -5.03686409e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -9.32286811e-02, 3.63957579e-02, -6.39778359e-02, 2.39290287e-02, 2.42230615e-02, -2.88616069e-02, 7.87920362e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (99.0, -2.11760988e-01, 7.64487744e-03, -6.95636728e-02, 6.47477005e-02, -7.0018312e-02, 5.92628635e-02, -1.45293308e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-96.047, -8.55708426e-02, -5.68898321e-02, 1.65144512e-01, -2.87513078e-01, 3.20402584e-01, -2.2802272e-01, 1.00266251e-01, -2.44836989e-02, 2.54189388e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 3.19856003e-02, -4.91352443e-02, 6.10346397e-02, -3.84952465e-02, 1.14574687e-02, -6.26874728e-04, -3.63428858e-04, 5.19186902e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-1.0, 1.3189187e-01, -1.88461192e-01, 2.09703242e-01, -1.83372744e-01, 1.30010009e-01, -7.19426082e-02, 3.01495125e-02, -8.88956452e-03, 1.67681915e-03, -1.7840796e-04, 8.0879124e-06, 0.0, 0.0, 0.0),
    16: (0.0, -3.47435525e-02, -1.41215626e-01, 1.97379282e-01, -1.52864228e-01, 7.86220867e-02, -2.84101949e-02, 7.40364776e-03, -1.4088989e-03, 1.96195664e-04, -1.98021292e-05, 1.41178691e-06, -6.74698157e-08, 1.94014744e-09, -2.53787569e-11),
    17: (-1.0, -2.83184259e-01, 1.56613871e-01, -7.23460991e-02, 2.6065474e-02, -7.27785322e-03, 1.57547916e-03, -2.63806106e-04, 3.38944429e-05, -3.29414491e-06, 2.36871977e-07, -1.21710405e-08, 4.21399061e-10, -8.78664519e-12, 8.31630917e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774728B2/embodiment-4")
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
