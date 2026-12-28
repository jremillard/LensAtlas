"""US8743486B2/embodiment-6: miniature camera lens, 3 elements, 2.7 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.7 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.065, None),  # 1: stop
    (1.256, 0.378, (1.544, 56.1)),
    (4.965, 0.522, None),
    (3.476, 0.32, (1.544, 56.1)),
    (10.186, 0.23, None),  # 5
    (-105.064, 1.0, (1.65, 21.4)),
    (4.199, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.44184, -5.8952e-02, 2.1439e-01, -7.9876e-01, -1.0205e+00, -3.3384e+00, 2.6328e+01),
    3: (3.9177, -4.6993e-02, -4.9807e-01, 1.6468e+00, -4.8727e+00, 1.8003e+00, 6.5487e+00),
    4: (6.1959, -6.4678e-02, 1.6657e-01, -1.8297e+00, 2.1445e+00, 2.2366e+00, -5.0333e+00),
    5: (100.0, -7.0414e-02, -1.9994e-01, -3.0828e-01, 2.7142e-01, -6.3452e-01, 9.1165e-01),
    6: (100.0, -2.5585e-01, -4.9502e-01, 9.3445e-01, -6.6116e-01, -3.2966e+00, 3.1644e+00),
    7: (3.3449, -1.3943e-01, 6.1331e-02, -3.6062e-02, 5.5107e-04, 4.6376e-03, -9.8422e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743486B2/embodiment-6")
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
