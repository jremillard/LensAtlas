"""US10310223B2/embodiment-6: miniature camera lens, 6 elements, 8.58 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.58 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.099, 1.069, (1.53, 55.8)),  # 1
    (-15.536, -0.055, None),
    (INF, 0.292, None),  # 3: stop
    (10.406, 0.33, (1.614, 25.6)),
    (27.933, 0.16, None),  # 5
    (7.764, 0.33, (1.639, 23.3)),
    (2.079, 2.3, None),
    (6.387, 1.2, (1.584, 28.2)),
    (5.131, 0.197, None),
    (1.874, 0.446, (1.53, 55.8)),  # 10
    (3.034, 0.986, None),
    (-8.322, 0.686, (1.535, 56.3)),
    (12.687, 0.5, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.504, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.045413, 2.4096e-05, -3.0386e-04, 1.2119e-04, -2.0872e-05, 6.0428e-06, 0.0, 0.0),
    2: (25.284, -6.0473e-03, 5.7351e-03, -1.7062e-03, 3.0941e-04, -2.495e-05, 0.0, 0.0),
    4: (-28.352, -1.7493e-02, 1.6078e-02, -8.2424e-03, 2.3593e-03, -4.504e-04, 3.7254e-05, 0.0),
    5: (-18.991, 3.4978e-02, -8.7681e-03, 7.8642e-04, -1.2627e-03, 3.8988e-04, -3.4714e-05, 0.0),
    6: (14.151, 2.3174e-02, -1.9431e-02, 8.6129e-03, -3.7045e-03, 8.8565e-04, -8.7489e-05, 0.0),
    7: (-0.77307, -2.1146e-02, 3.571e-03, 3.903e-04, -4.5292e-05, 6.036e-06, 0.0, 0.0),
    8: (5.1123, -8.6759e-04, 2.0772e-03, -4.9263e-04, 8.129e-05, -6.4926e-06, 0.0, 0.0),
    9: (-90.0, -4.1392e-02, 3.7114e-02, -1.5954e-02, 4.5916e-03, -7.8931e-04, 7.4246e-05, -2.8043e-06),
    10: (-7.6307, -5.4481e-02, 3.4126e-02, -1.1605e-02, 2.2238e-03, -2.3688e-04, 1.2029e-05, -1.8699e-07),
    11: (-12.795, -2.9021e-02, 1.499e-02, -2.2885e-03, -2.8294e-04, 1.4003e-04, -1.7144e-05, 6.0698e-07),
    12: (7.3461, -5.1365e-02, 3.0128e-02, -6.9258e-03, 9.4152e-04, -7.2246e-05, 2.7857e-06, -6.5799e-08),
    13: (-90.0, -3.7644e-02, 1.6897e-02, -3.4739e-03, 4.0721e-04, -3.1173e-05, 2.0688e-06, -9.6355e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-6")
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
