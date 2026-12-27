"""US10209488B2/embodiment-2: wide-angle lens, 5 elements, 2.06 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.06 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.763, 0.25, (1.523, 52.3)),  # 1
    (-3.459, 0.774, None),
    (INF, 0.045, None),  # 3: stop
    (-196.078, 0.827, (1.544, 56)),
    (-1.089, 0.035, None),  # 5
    (1.873, 0.2, (1.671, 19.5)),
    (1.163, 0.481, None),
    (-3.537, 0.945, (1.523, 52.3)),
    (-0.964, 0.232, None),
    (2.472, 0.549, (1.671, 19.5)),  # 10
    (0.851, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.056, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.3517, 2.888e-01, -2.4258e-01, 2.0669e-01, -1.1755e-01, 3.9922e-02, -5.7489e-03, 0.0),
    2: (6.0888, 3.6984e-01, -3.5596e-01, 5.0688e-01, -4.878e-01, 2.8857e-01, -6.8152e-02, 0.0),
    4: (90.0, -7.5996e-02, -5.0373e-01, 2.9948e+00, -1.1476e+01, 1.5245e+01, 0.0, 0.0),
    5: (-1.0066, 7.7279e-02, -5.2128e-01, 1.4049e+00, -2.2675e+00, 1.2245e+00, 0.0, 0.0),
    6: (1.044, -3.2864e-01, 1.5083e-01, 2.6908e-01, -7.3781e-01, 5.7993e-01, -1.5309e-01, 0.0),
    7: (-1.546, -3.6925e-01, 4.7203e-01, -3.7995e-01, 1.3577e-01, -1.8141e-03, -6.7134e-03, 0.0),
    8: (-3.7223, 1.0651e-01, -1.5449e-01, 2.6064e-01, -1.9296e-01, 6.636e-02, -8.4822e-03, -1.7891e-04),
    9: (-1.3498, 2.912e-02, 5.5096e-02, -1.647e-01, 2.0131e-01, -9.8933e-02, 2.1557e-02, -1.7652e-03),
    10: (-61.709, -1.0197e-01, -5.8935e-02, 1.0248e-01, -5.7757e-02, 1.6512e-02, -2.3623e-03, 1.3309e-04),
    11: (-5.1855, -8.02e-02, 3.0199e-02, -6.0165e-03, 4.1242e-04, 4.6884e-05, -9.3638e-06, 4.1012e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209488B2/embodiment-2")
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
