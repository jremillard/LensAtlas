"""US10768394B2/embodiment-2: miniature camera lens, 4 elements, 1.77 mm, f/2.4. Optiland 0.7.1.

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
EPD = 1.77 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.106, None),  # 1: stop
    (-0.743, 0.258, (1.536, 56.1)),
    (-0.721, 0.02, None),
    (-4.722, 0.465, (1.535, 56)),
    (-165.404, 0.466, None),  # 5
    (2.176, 1.073, (1.535, 56)),
    (-0.792, 0.382, None),
    (-0.444, 0.663, (1.641, 19.5)),
    (-0.708, 1.028, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.9064, 7.6687e-01, -2.0549e+00, 5.1191e+00, -1.7353e+00, 0.0, 0.0, 0.0),
    3: (0.13395, 1.3211e+00, -1.0519e+00, -6.5383e-01, 2.1768e+01, 0.0, 0.0, 0.0),
    4: (40.453, -7.488e-01, 5.3914e-01, -6.6464e+00, 2.0922e+01, 1.0879e+00, 0.0, 0.0),
    5: (36.754, -1.4123e+00, 2.7207e+00, -8.0971e+00, 1.7277e+01, -2.2501e+01, 1.3091e+01, 0.0),
    6: (-2.6001, -3.843e-01, -4.6968e-02, -8.0994e-02, -4.3946e-01, 1.0367e+00, -4.5248e-01, 0.0),
    7: (-0.89424, 4.0381e-01, -8.2229e-01, 8.2164e-01, -4.7579e-01, 1.1659e-01, 1.0679e-02, 0.0),
    8: (-2.1969, -2.6884e-02, -2.8301e-01, 6.1671e-01, -4.4992e-01, 1.5039e-01, -1.9699e-02, 0.0),
    9: (-2.1112, 2.1469e-02, -1.1032e-01, 1.1482e-01, -5.2335e-02, 7.6263e-03, 2.002e-03, -6.1907e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10768394B2/embodiment-2")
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
