"""US11099359B2/embodiment-17: miniature camera lens, 5 elements, 3.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4262, None),  # 1: stop
    (1.5128, 0.6714, (1.546, 54.11)),
    (6.7773, 0.0741, None),
    (7.1844, 0.212, (1.666, 20.37)),
    (3.1118, 0.2699, None),  # 5
    (7.977, 0.2821, (1.546, 54.11)),
    (10.5176, 0.1937, None),
    (INF, 0.28, (1.645, 23.53)),
    (INF, 0.4012, None),
    (11.8552, 0.5793, (1.546, 54.11)),  # 10
    (-1.2673, 0.1563, None),
    (-3.0408, 0.4, (1.536, 55.87)),
    (1.3471, 0.5676, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.2924, None),  # 15
    (INF, 0.007105, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.2888, 7.9224e-02, -5.1345e-03, 4.8938e-03, 2.7895e-02, -1.8432e-01, 3.7757e-01, -3.8239e-01, 1.8621e-01, -3.5702e-02),
    3: (-4.9, -1.1971e-01, -2.1795e-02, 1.3933e+00, -5.8666e+00, 1.315e+01, -1.7814e+01, 1.4473e+01, -6.4742e+00, 1.2228e+00),
    4: (-29.2579, -1.6815e-01, 2.0003e-01, 1.2095e+00, -5.9832e+00, 1.4022e+01, -1.9648e+01, 1.6661e+01, -7.8346e+00, 1.5597e+00),
    5: (-3.6533, -1.1098e-01, 8.0044e-01, -4.6194e+00, 2.2892e+01, -7.245e+01, 1.4126e+02, -1.6466e+02, 1.0537e+02, -2.8439e+01),
    6: (0.0, -1.7182e-01, 6.9647e-01, -5.2064e+00, 2.3749e+01, -6.8734e+01, 1.2462e+02, -1.3719e+02, 8.3621e+01, -2.1529e+01),
    7: (0.0, -1.6233e-01, 5.2476e-01, -3.0825e+00, 1.0872e+01, -2.4231e+01, 3.3925e+01, -2.9055e+01, 1.3927e+01, -2.8428e+00),
    8: (-6487104.431, -1.6634e-01, -8.6669e-02, 5.2933e-01, -1.3867e+00, 2.4706e+00, -2.8596e+00, 2.0256e+00, -7.8323e-01, 1.2508e-01),
    9: (-6487104.431, -1.3735e-01, -1.3949e-01, 4.803e-01, -8.393e-01, 9.5513e-01, -6.356e-01, 2.3805e-01, -4.6726e-02, 3.7365e-03),
    10: (1.3395, 4.3252e-02, -1.2947e-02, -8.1014e-02, 1.0375e-01, -9.3529e-02, 5.0835e-02, -1.4954e-02, 2.2184e-03, -1.3098e-04),
    11: (-8.0114, 1.2358e-02, 1.6073e-01, -1.9362e-01, 1.0017e-01, -3.5452e-02, 1.0767e-02, -2.4753e-03, 3.2983e-04, -1.8137e-05),
    12: (-1.5394, -6.8016e-02, 2.7484e-02, -1.2685e-03, 6.723e-04, -8.2096e-04, 2.56e-04, -3.6883e-05, 2.6123e-06, -7.3945e-08),
    13: (-11.3239, -9.9525e-02, 5.3793e-02, -2.3813e-02, 6.5679e-03, -9.0941e-04, 1.9856e-06, 1.6465e-05, -1.9162e-06, 6.9711e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099359B2/embodiment-17")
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
