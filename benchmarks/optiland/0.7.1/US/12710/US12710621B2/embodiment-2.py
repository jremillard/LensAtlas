"""US12710621B2/embodiment-2: wide-angle lens, 4 elements, 1.78 mm, f/2.42. Optiland 0.7.1.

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
EPD = 1.78 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.091, None),  # 1: stop
    (0.7688, 0.27, (1.497, 81.6)),
    (2.0928, 0.063, None),
    (INF, 0.095, None),
    (-2.9973, 0.133, (1.669, 19.5)),  # 5
    (-2.4896, 0.098, None),
    (-1.0526, 0.286, (1.544, 56)),
    (-0.7017, 0.109, None),
    (INF, 0.419, None),
    (1.2964, 0.234, (1.534, 56)),  # 10
    (0.5711, 0.486, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0340142, -1.3901496e-01, 8.77433518e+00, -1.72857252e+02, 1.54221532e+03, -2.83731838e+02, -1.02231427e+05, 7.25179884e+05, -1.62857264e+06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.5834, -2.5199959e-01, 7.7207175e+00, -2.36097148e+02, 3.76318253e+03, -3.96628983e+04, 2.63201992e+05, -9.92158825e+05, 1.60979538e+06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-2.34086, -7.36003063e-01, 2.10789014e+01, -1.87741796e+03, 5.82631795e+04, -1.06104269e+06, 1.2183213e+07, -8.87828151e+07, 3.96980639e+08, -9.88534402e+08, 1.04336237e+09, 0.0, 0.0, 0.0),
    6: (-91.8949, 2.37291018e+00, -1.22802277e+02, 3.45094893e+03, -6.65392755e+04, 8.72892227e+05, -7.85075966e+06, 4.83692097e+07, -2.00280351e+08, 5.31698449e+08, -8.155631e+08, 5.47956114e+08, 0.0, 0.0),
    7: (-5.93483, 1.97721945e+00, -3.70979791e+01, 6.05440501e+02, -6.54229789e+03, 4.68963014e+04, -2.24476097e+05, 7.15433677e+05, -1.48927188e+06, 1.92864982e+06, -1.39408773e+06, 4.22279779e+05, 0.0, 0.0),
    8: (-1.20918, -3.61909248e-01, 1.86604216e+01, -3.67505815e+02, 4.58917423e+03, -3.68954299e+04, 2.00161524e+05, -7.49696966e+05, 1.95744964e+06, -3.55392093e+06, 4.40079514e+06, -3.54647356e+06, 1.67730083e+06, -3.53304918e+05),
    10: (-13.274, -9.77063528e-01, -3.2626966e+00, 2.80753702e+01, -9.38649136e+01, 1.84832249e+02, -2.35623369e+02, 2.02695614e+02, -1.19244682e+02, 4.7424946e+01, -1.22145567e+01, 1.84089259e+00, -1.23348881e-01, 0.0),
    11: (-1.26319, -2.03350607e+00, 2.30222237e+00, 6.62153827e+00, -3.60436266e+01, 8.10790699e+01, -1.12101593e+02, 1.04142731e+02, -6.70403348e+01, 3.00379895e+01, -9.20406847e+00, 1.84005405e+00, -2.16284663e-01, 1.13355533e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12710621B2/embodiment-2")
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
