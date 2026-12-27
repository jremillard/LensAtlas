"""US11480758B2/embodiment-2: miniature camera lens, 4 elements, 2.628 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.628 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.9, (2.001, 25.44)),  # 1
    (INF, 0.079, None),
    (INF, -0.005, None),  # 3: stop
    (2.011534376, 0.724, (1.5365, 55.885)),
    (-2.245428184, 0.052, None),  # 5
    (-15.16428761, 0.201, (1.661, 20.39)),
    (3.656060391, 0.411, None),
    (-1.808139481, 0.715, (1.5365, 55.885)),
    (-0.723417212, 0.035, None),
    (3.251740212, 0.566, (1.5365, 55.885)),  # 10
    (0.695171313, 0.385, None),
    (INF, 0.21, None),
    (INF, 0.468, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-106.5302, 1.544889e+00, -1.699897e+01, 1.541496e+02, -1.007372e+03, 4.418588e+03, -1.251639e+04, 2.173795e+04, -2.095042e+04, 8.605635e+03),
    5: (-34.20822, -3.488536e-01, -7.916512e-01, 5.191618e+00, -1.159425e+01, 1.622544e+01, -2.196937e+01, 1.619696e+01, 0.0, 0.0),
    6: (67.23128, 1.360689e-01, -3.006572e+00, 1.7702e+01, -6.806193e+01, 1.960053e+02, -3.795478e+02, 4.337228e+02, -2.531546e+02, 5.494106e+01),
    7: (-129.3688, 4.729464e-01, -3.038738e+00, 1.535044e+01, -6.057158e+01, 1.714816e+02, -3.175374e+02, 3.589806e+02, -2.230358e+02, 5.778849e+01),
    8: (-7.261868, -1.447585e-01, 1.974023e+00, -1.902085e+01, 9.696502e+01, -3.034269e+02, 5.921085e+02, -7.040126e+02, 4.694851e+02, -1.350431e+02),
    9: (-2.026755, 4.291564e-01, -5.381552e-01, -4.41017e-01, 2.499179e+00, -2.705181e+00, -5.703397e-01, 3.18867e+00, -2.1354e+00, 4.396995e-01),
    10: (-208.5678, 1.362519e-01, -1.060854e+00, 2.231366e+00, -2.724473e+00, 2.085101e+00, -1.000009e+00, 2.898341e-01, -4.5997e-02, 3.026761e-03),
    11: (-5.716032, -1.427517e-01, 7.674481e-02, -1.617988e-02, -1.282651e-02, 1.18454e-02, -4.688743e-03, 1.071571e-03, -1.390997e-04, 7.991373e-06),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480758B2/embodiment-2")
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
