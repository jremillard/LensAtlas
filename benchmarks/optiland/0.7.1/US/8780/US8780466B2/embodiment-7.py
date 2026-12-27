"""US8780466B2/embodiment-7: miniature camera lens, 5 elements, 2.18 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.18 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.134, None),  # 1: stop
    (1.145, 0.319, (1.544, 55.9)),
    (1.729, 0.139, None),
    (1.223, 0.24, (1.64, 23.3)),
    (0.901, 0.081, None),  # 5
    (3.285, 0.531, (1.544, 55.9)),
    (-0.939, 0.178, None),
    (-0.437, 0.26, (1.64, 23.3)),
    (-0.68, 0.03, None),
    (0.765, 0.37, (1.544, 55.9)),  # 10
    (0.696, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.23906, -1.4737e-02, 6.7195e-01, -1.7177e+00, 3.2739e+00, -6.0469e-01, 8.5519e-02, 0.0),
    3: (-24.164, -8.6717e-02, 3.0259e-01, 9.3193e-01, -5.886e+00, 7.0353e+00, -1.2268e-01, 0.0),
    4: (-11.222, -8.2336e-01, -3.6871e-01, 1.5142e+00, -5.3035e+00, -6.5276e+00, 7.8495e-02, 0.0),
    5: (-4.1454, -7.8574e-01, 3.9256e-01, -3.3514e-01, -1.3146e+00, -2.5214e+00, 5.5828e+00, 0.0),
    6: (-41.354, -2.0061e-01, -4.4667e-01, 5.9627e-02, 1.3565e+00, 1.2123e+00, -1.7665e+00, -1.8204e+00),
    7: (-0.015168, -2.3709e-01, 3.9371e-01, -8.2754e-01, 9.7923e-01, 4.0437e+00, -1.7106e+00, 0.0),
    8: (-2.8153, -4.4107e-01, -5.5618e-01, 1.8404e+00, -9.3954e-01, 1.7649e+00, 2.5464e+00, -4.5681e+00),
    9: (-0.82458, 5.9236e-01, -8.1462e-01, 3.0593e-01, 6.8584e-01, 1.3902e-01, -1.9794e-01, 1.6963e-01),
    10: (-6.0177, -5.1143e-01, 9.9703e-02, -1.2523e-01, 1.6407e-02, 1.1515e-01, 1.7369e-01, -1.4259e-01),
    11: (-4.4272, -3.3904e-01, 1.4687e-01, -5.7906e-02, 8.6452e-03, 3.1662e-03, 8.3679e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780466B2/embodiment-7")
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
