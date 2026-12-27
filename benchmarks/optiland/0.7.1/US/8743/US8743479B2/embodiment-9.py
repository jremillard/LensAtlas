"""US8743479B2/embodiment-9: miniature camera lens, 5 elements, 2.7 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.7 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.101, None),  # 1: stop
    (1.45195, 0.506, (1.535, 56.3)),
    (44.0146, 0.224, None),
    (-8.4572, 0.22, (1.634, 23.8)),
    (2.24926, 0.052, None),  # 5
    (3.359, 0.475, (1.53, 55.8)),
    (-1.34867, 0.356, None),
    (-0.83992, 0.395, (1.614, 25.6)),
    (-0.77894, 0.049, None),
    (-18.6916, 0.795, (1.53, 55.8)),  # 10
    (1.19203, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.208, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.173756, -3.16663e-02, 3.00455e-03, -8.63934e-02, 1.43901e-01, -1.10184e+00, 8.55186e-02, 0.0),
    3: (-90.0, -1.41891e-01, -3.03651e-01, 4.83118e-01, -1.1082e+00, -3.28611e-02, -1.22676e-01, 0.0),
    4: (-2.63103, -6.23645e-01, 7.16818e-01, -1.15318e+00, 4.09945e-01, -1.16409e-01, 7.8495e-02, 0.0),
    5: (-18.2068, -3.43763e-01, 4.03655e-01, -4.3461e-01, 4.1094e-02, -4.60316e-02, 3.67944e-02, 0.0),
    6: (11.5179, -1.66933e-01, -2.08559e-01, 5.28194e-01, -1.65333e-01, -1.71689e+00, 2.9572e+00, -1.77434e+00),
    7: (0.448898, 4.54087e-02, -1.75617e-02, 5.03578e-02, 6.90734e-01, -5.50528e-01, 1.1565e-03, 0.0),
    8: (-0.684863, -7.75668e-02, -2.23908e-01, 1.19649e+00, -1.32342e+00, 5.07192e-01, 3.95168e-01, -4.07617e-01),
    9: (-0.570639, 1.05188e-01, -1.06409e-02, 8.82313e-02, 1.11069e-01, -6.00196e-02, -4.71622e-02, 4.88474e-02),
    10: (-20.0, -2.39529e-01, 1.0374e-01, -4.96521e-02, 1.21381e-02, 5.31833e-03, -4.75049e-04, -6.22991e-04),
    11: (-5.59886, -9.54901e-02, 4.41261e-02, -2.07573e-02, 5.93182e-03, -9.41511e-04, 6.12254e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743479B2/embodiment-9")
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
