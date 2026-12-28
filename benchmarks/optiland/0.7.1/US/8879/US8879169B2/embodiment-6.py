"""US8879169B2/embodiment-6: miniature camera lens, 3 elements, 1.64 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.64 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.037, None),  # 1: stop
    (0.798, 0.545, (1.514, 56.8)),
    (15.728, 0.17, None),
    (-0.559, 0.181, (1.633, 23.4)),
    (-1.1, 0.03, None),  # 5
    (0.607, 0.535, (1.514, 56.8)),
    (0.9, 0.2, None),
    (INF, 0.1, (1.491, 52.6)),
    (INF, 0.05, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.06, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.826, 3.0011e+00, -2.3432e+01, 1.7258e+02, -7.0543e+02, 4.8799e+02, 0.0),
    3: (0.0, 1.2978e-01, -1.2237e+01, 5.3713e+01, -2.544e+02, 1.6541e+02, 0.0),
    4: (0.42639, 4.9898e+00, -4.5047e+01, 2.3387e+02, -4.7041e+02, 1.0946e+02, 0.0),
    5: (-2.4585, -7.6669e-01, 3.1551e+00, -1.7702e+01, 1.7629e+02, -3.4664e+02, 0.0),
    6: (-9.3206, -9.1142e-01, 2.0806e+00, -2.0438e+00, 8.1875e-01, 4.7063e-02, -1.3014e-01),
    7: (-5.5852, -2.8255e-01, 1.9539e-01, 6.9216e-02, -2.6072e-01, 2.0213e-01, -6.0054e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879169B2/embodiment-6")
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
