"""US8314999B1/embodiment-1: miniature camera lens, 4 elements, 3.38 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.38 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.088, None),  # 1: stop
    (1.26407, 0.491, (1.544, 55.9)),
    (-529.4469, 0.063, None),
    (-374.2676, 0.399, (1.634, 23.8)),
    (3.1152, 0.612, None),  # 5
    (6.096, 0.578, (1.544, 55.9)),
    (1.80556, 0.134, None),
    (1.08879, 0.565, (1.544, 55.9)),
    (1.31359, 0.5, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.164, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.76182, 1.85855e-01, -1.45442e-01, -1.80787e-01, -2.01145e-01, 9.287e-01, -1.48356e+00, -1.63971e+00),
    3: (-1.0, -3.48226e-01, 1.55618e-01, 1.27383e-02, -3.11911e-01, -1.01008e-01, 1.83154e-01, -1.89123e+00),
    4: (-1.0, -2.79538e-01, 3.93039e-01, -4.70498e-03, 3.22318e-01, -2.57407e-01, -2.11174e+00, 1.92789e+00),
    5: (5.51384, -1.89453e-03, 2.77845e-01, 5.96355e-02, -2.04069e-01, 9.88271e-02, 1.73591e+00, -2.3897e+00),
    6: (11.7818, -3.3228e-02, -2.74686e-01, 3.27609e-01, -2.04789e-01, 0.0, 0.0, 0.0),
    7: (-16.6, -7.41522e-02, 3.37926e-02, -3.22489e-02, 1.31327e-02, -3.66167e-03, 4.55525e-04, 0.0),
    8: (-0.773387, -6.19342e-01, 5.17309e-01, -3.45146e-01, 1.23394e-01, -2.06567e-02, 1.26043e-03, 0.0),
    9: (-1.0173, -3.67362e-01, 2.30009e-01, -1.10388e-01, 2.84623e-02, -4.15664e-03, 3.26165e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8314999B1/embodiment-1")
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
