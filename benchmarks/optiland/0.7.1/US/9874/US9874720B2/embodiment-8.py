"""US9874720B2/embodiment-8: miniature camera lens, 5 elements, 4.05 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.05 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.467, 0.516, (1.544, 55.9)),  # 1
    (16.705, -0.001, None),
    (INF, 0.046, None),  # 3: stop
    (-30.202, 0.23, (1.639, 23.5)),
    (3.865, 0.275, None),  # 5
    (21.016, 0.353, (1.639, 23.5)),
    (-20.57, 0.634, None),
    (4.434, 0.434, (1.639, 23.5)),
    (2.55, 0.31, None),
    (1.616, 0.79, (1.544, 55.9)),  # 10
    (1.499, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.7176, 1.0448e-01, -5.7505e-02, 8.3519e-02, -1.9767e-01, 1.4725e-01, -6.2689e-02, -1.6835e-02),
    2: (-90.0, -1.8731e-01, 4.0362e-01, -4.2358e-01, 2.9514e-01, -4.8274e-01, 5.656e-01, -2.8763e-01),
    4: (-90.0, -1.7331e-01, 6.3574e-01, -4.0759e-01, -7.7476e-01, 2.1229e+00, -1.9259e+00, 6.0436e-01),
    5: (-30.69, -3.9935e-03, 4.6459e-01, -1.2196e+00, 3.067e+00, -5.4701e+00, 5.6807e+00, -2.4295e+00),
    6: (90.0, -1.9372e-01, 1.0723e-01, -3.7569e-01, 9.6879e-01, -1.6133e+00, 1.5718e+00, -5.3975e-01),
    7: (-26.176, -1.3359e-01, -1.0344e-02, 1.5628e-01, -4.284e-01, 6.8465e-01, -5.2614e-01, 1.8792e-01),
    8: (-30.443, -3.4965e-02, 2.5686e-02, -1.1966e-01, 1.3477e-01, -8.4816e-02, 2.7249e-02, -3.3318e-03),
    9: (-59.043, 3.4456e-02, -5.9695e-02, 2.9831e-02, -1.062e-02, 2.7247e-03, -4.0503e-04, 2.4167e-05),
    10: (-17.769, -7.7629e-02, 3.0829e-03, 7.0914e-03, -1.7832e-03, 1.3672e-04, 2.9414e-06, -6.0969e-07),
    11: (-8.5133, -4.4041e-02, 9.0785e-03, -3.2398e-03, 8.0156e-04, -1.2422e-04, 1.1017e-05, -4.0003e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9874720B2/embodiment-8")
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
