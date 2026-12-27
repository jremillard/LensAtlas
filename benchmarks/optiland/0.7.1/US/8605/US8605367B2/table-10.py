"""US8605367B2/table-10: miniature camera lens, 5 elements, 1.93 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.93 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (0.78578, 0.301, (1.544, 55.9)),
    (2.58943, 0.092, None),
    (3.8762, 0.203, (1.634, 23.8)),
    (1.66789, 0.039, None),  # 5
    (1.80062, 0.206, (1.634, 23.8)),
    (1.39362, 0.128, None),
    (-62.0572, 0.351, (1.544, 55.9)),
    (-0.61716, 0.114, None),
    (5.7666, 0.214, (1.544, 55.9)),  # 10
    (0.56881, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.646461, 1.17162e-01, -5.98032e-01, 4.77091e+00, -3.21356e+01, -2.0625e+01, 0.0, 0.0),
    3: (-84.3147, -3.37901e-01, -5.9661e+00, 1.87412e+01, -8.19101e+01, 1.58248e+02, 0.0, 0.0),
    4: (-86.6712, -1.04759e+00, -4.65008e+00, 9.25331e+00, 1.83967e+01, 7.40872e+01, 0.0, 0.0),
    5: (4.97641, 2.62964e-02, -2.76991e+00, 1.2986e+01, 0.0, 0.0, 0.0, 0.0),
    6: (2.71397, 4.11669e-02, -6.04591e-01, 2.81269e+00, 1.21124e+00, -1.40591e+01, 0.0, 0.0),
    7: (-2.17672, -1.71178e-01, -1.59963e-02, 5.29433e-01, 4.80605e-01, 1.8936e-01, 0.0, 0.0),
    8: (-55.0064, 1.73077e-01, -2.01715e-01, 4.01878e+01, -3.92394e+02, 1.70888e+03, -3.77429e+03, 3.30814e+03),
    9: (-4.19553, -2.76648e-01, 1.03614e+00, 1.79865e+01, -4.67154e+01, -3.10759e+01, 1.78803e+02, -1.34945e+02),
    10: (-87.906, -1.98911e+00, 7.8135e+00, -1.80231e+01, 2.79329e+01, -2.76115e+01, 1.54542e+01, -3.7546e+00),
    11: (-6.07588, -1.22683e+00, 3.76999e+00, -8.60952e+00, 1.28219e+01, -1.20815e+01, 6.48214e+00, -1.48589e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8605367B2/table-10")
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
