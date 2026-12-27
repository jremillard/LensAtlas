"""US9557532B2/embodiment-1: miniature camera lens, 6 elements, 4.33 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.33 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.237, None),  # 1: stop
    (1.855, 0.561, (1.535, 55.7)),
    (-9.019, 0.03, None),
    (2.105, 0.24, (1.65, 21.4)),
    (1.278, 0.346, None),  # 5
    (-3.334, 0.457, (1.53, 55.8)),
    (-2.509, 0.021, None),
    (2.403, 0.256, (1.544, 55.9)),
    (3.123, 0.258, None),
    (-1.548, 0.489, (1.65, 21.4)),  # 10
    (-1.994, 0.445, None),
    (2.281, 0.538, (1.53, 55.8)),
    (1.634, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.523, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2459, -1.8945e-05, -6.2094e-03, 3.8345e-03, -6.3266e-02, 9.4009e-02, -5.8433e-02, 0.0),
    3: (-90.0, -3.2886e-02, 1.0465e-01, -1.4585e-01, 1.9972e-02, 4.3283e-02, -2.883e-02, 0.0),
    4: (-12.615, -4.7884e-02, 6.3203e-02, -1.0332e-02, -1.0813e-01, 5.1147e-02, 1.1229e-02, 0.0),
    5: (-3.8549, -2.6848e-02, -7.9173e-03, 1.1077e-01, -2.3653e-01, 1.4616e-01, -1.2848e-02, 0.0),
    6: (-41.326, 1.4211e-02, -4.4109e-02, 7.6527e-02, 7.5126e-03, 2.0244e-03, 0.0, 0.0),
    7: (-21.711, -7.3659e-02, 4.786e-02, 4.7931e-02, -1.9401e-02, 3.25e-03, 0.0, 0.0),
    8: (-4.7161, -1.3628e-01, -7.468e-03, 6.4602e-03, -6.57e-02, 1.9689e-02, 6.3824e-02, -6.7805e-02),
    9: (-6.6469, -5.1368e-02, -4.2785e-02, 5.0975e-03, 8.7719e-03, -6.0531e-03, 1.7198e-03, 0.0),
    10: (-7.9572, 1.9576e-02, -2.6742e-02, 8.5962e-02, -4.8001e-02, 7.1044e-03, 3.3272e-03, -2.52e-03),
    11: (-0.59912, 8.8923e-02, -4.7282e-02, 3.1665e-02, 1.0429e-02, -4.8899e-03, -3.949e-03, 1.3597e-03),
    12: (-6.1347, -1.9757e-01, 9.4988e-02, -6.4935e-02, 3.8628e-02, -1.2251e-02, 1.8969e-03, -1.1476e-04),
    13: (-6.5357, -1.1121e-01, 3.6453e-02, -1.4221e-02, 4.4849e-03, -9.0047e-04, 1.0066e-04, -5.0811e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557532B2/embodiment-1")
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
