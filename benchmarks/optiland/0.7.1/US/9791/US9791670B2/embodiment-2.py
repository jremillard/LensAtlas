"""US9791670B2/embodiment-2: wide-angle lens, 6 elements, 1.23 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.23 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.156, 0.316, (1.544, 55.9)),  # 1
    (0.632, 0.487, None),
    (1.073, 0.403, (1.645, 22.5)),
    (1.007, 0.271, None),
    (INF, -0.008, None),  # 5: stop
    (4.609, 0.495, (1.535, 55.7)),
    (-0.93, 0.093, None),
    (-13.833, 0.697, (1.535, 55.7)),
    (-1.059, 0.076, None),
    (-1.344, 0.27, (1.645, 22.5)),  # 10
    (1.351, 0.04, None),
    (0.638, 0.8, (1.544, 55.9)),
    (8.813, 0.419, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.285, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.062694, 1.7715e-01, -3.2289e-01, 2.2767e-01, -8.9832e-02, 2.3859e-02, -4.9108e-03, 6.0765e-04),
    2: (-0.77175, 3.7902e-01, -8.7987e-01, 9.4688e-01, -5.3241e+00, 1.2348e+01, -1.1195e+01, 3.523e+00),
    3: (0.10203, -4.4158e-02, 1.412e+00, -8.3321e+00, 2.7021e+01, -5.1534e+01, 5.8472e+01, -3.5683e+01),
    4: (-1.8197, 1.0408e+00, -1.4223e+00, 1.0142e+02, -1.2939e+03, 9.2029e+03, -3.0881e+04, 4.0081e+04),
    6: (73.347, 4.4296e-01, -1.5785e+01, 3.7328e+02, -4.9099e+03, 3.6855e+04, -1.452e+05, 2.3223e+05),
    7: (-5.9589, -9.4897e-01, 7.7901e+00, -9.8073e+01, 7.0348e+02, -2.8651e+03, 6.1838e+03, -5.351e+03),
    8: (90.0, 4.6803e-01, -2.1324e+00, 6.27e+00, -1.3252e+01, 2.1989e+00, 3.5065e+01, -3.8438e+01),
    9: (-0.21221, 3.7134e-01, -1.1087e+00, -3.4985e+00, 1.9532e+01, -3.7505e+01, 3.286e+01, -1.0169e+01),
    10: (0.92211, 4.2203e-01, -3.691e-01, -4.5836e+00, 9.2953e+00, -7.6654e+00, 6.7683e+00, -3.7196e+00),
    11: (-42.143, -7.3321e-01, 2.8509e+00, -5.6666e+00, 5.8564e+00, -3.0255e+00, 5.6856e-01, 3.4356e-02),
    12: (-8.2127, 6.8748e-02, -9.1382e-01, 2.2292e+00, -2.5713e+00, 1.4212e+00, -3.0842e-01, 0.0),
    13: (-4.4046, 6.6934e-01, -1.6533e+00, 1.9444e+00, -1.3127e+00, 5.0231e-01, -1.0074e-01, 8.2114e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9791670B2/embodiment-2")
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
