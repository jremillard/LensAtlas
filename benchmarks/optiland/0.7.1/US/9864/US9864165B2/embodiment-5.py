"""US9864165B2/embodiment-5: miniature camera lens, 5 elements, 7.13 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.13 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.665, 0.957, (1.544, 55.9)),  # 1
    (-112.37, 0.1, None),
    (INF, -0.018, None),  # 3: stop
    (-118.385, 0.313, (1.639, 23.5)),
    (2.66, 0.671, None),  # 5
    (6.926, 0.424, (1.639, 23.5)),
    (105.471, 0.596, None),
    (-6.127, 0.3, (1.544, 55.9)),
    (146.368, 1.163, None),
    (-2.485, 0.535, (1.535, 55.7)),  # 10
    (-6.508, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.641, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.1391, 1.3136e-01, -6.9842e-02, 7.5535e-02, -7.2737e-02, 4.0547e-02, -8.7919e-03),
    2: (-90.0, -1.1634e-01, 2.9697e-01, -4.212e-01, 4.2028e-01, -2.3254e-01, 4.9679e-02),
    4: (-90.0, -1.6267e-01, 5.2503e-01, -8.3915e-01, 9.493e-01, -6.0646e-01, 1.5252e-01),
    5: (5.2125, -8.0311e-02, 2.7615e-01, -3.1062e-01, 2.8257e-01, -1.338e-01, -1.3059e-02),
    6: (8.9897, -6.491e-02, 2.6779e-03, 1.6944e-01, -1.0712e-01, 1.9231e-02, 0.0),
    7: (-90.0, -1.0014e-01, 1.7965e-02, 8.0595e-02, 1.3346e-02, -2.0164e-02, 0.0),
    8: (3.2314, -8.2511e-02, -1.6511e-01, 2.5622e-01, -4.0621e-02, -6.7256e-02, 2.4794e-02),
    9: (90.0, 5.158e-03, -1.1917e-01, 2.0478e-01, -1.2247e-01, 3.1964e-02, -3.1277e-03),
    10: (0.9368, -2.305e-02, 2.8865e-02, -1.3078e-02, 9.6413e-03, -3.6377e-03, 5.2187e-04),
    11: (8.5844, -7.6895e-02, 3.5085e-02, -1.1031e-02, 2.9452e-03, -5.1055e-04, 3.3365e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864165B2/embodiment-5")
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
