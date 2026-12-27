"""US10185121B2/embodiment-5: miniature camera lens, 4 elements, 1.065 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 1.065 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.012, None),  # 1: stop
    (1.209337691, 0.352, (1.545, 55.96)),
    (-0.835612099, -0.098, None),
    (INF, 0.194, None),
    (-0.552578628, 0.185, (1.642, 22.46)),  # 5
    (-2.284668264, 0.025, None),
    (-0.733142374, 0.251, (1.545, 55.96)),
    (-0.341525655, 0.025, None),
    (0.55353551, 0.2, (1.642, 22.46)),
    (0.341899552, 0.251, None),  # 10
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.22, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-157.151, 1.063654e+01, -5.927674e+02, 2.915002e+04, -1.097066e+06, 2.857065e+07, -4.940261e+08, 5.385417e+09, -3.342769e+10, 8.990319e+10),
    3: (1.117142, -3.553512e+00, -1.477575e+01, 6.350062e+02, -9.902349e+03, 9.376817e+04, -5.999867e+05, 1.766116e+06, 0.0, 0.0),
    5: (0.4478974, -1.198385e+01, 1.756887e+02, -3.167006e+03, 4.943407e+04, -2.879514e+05, -2.284758e+06, 4.279144e+07, -2.314931e+08, 4.534074e+08),
    6: (14.41165, -1.506102e+01, 2.82615e+02, -2.682782e+03, 4.630282e+02, 2.396452e+05, -2.392839e+06, 1.115125e+07, -2.639788e+07, 2.573498e+07),
    7: (-38.45446, -1.501824e+01, 4.771073e+02, -7.479827e+03, 6.96981e+04, -4.312107e+05, 1.847976e+06, -5.34054e+06, 9.321846e+06, -7.33225e+06),
    8: (-1.167702, 7.725051e+00, -7.238098e+01, 7.791394e+02, -6.161901e+03, 2.712685e+04, -5.917218e+04, 5.062822e+04, 0.0, 0.0),
    9: (-1.635223, -1.524485e+00, -2.717537e+00, 3.981685e+01, -2.578105e+02, 7.409146e+02, -9.144354e+02, 3.180964e+02, 0.0, 0.0),
    10: (-5.080663, -1.890913e-01, 2.608551e+00, -4.458892e+01, 2.397539e+02, -7.213233e+02, 1.339162e+03, -1.524256e+03, 9.750035e+02, -2.692069e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185121B2/embodiment-5")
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
