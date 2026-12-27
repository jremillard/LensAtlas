"""US8941933B2/embodiment-3: four-element phone lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

ROWS = [  # radius, thickness, glass, K, A4 to A16
    (INF, -0.069, None),
    (0.611, 0.289, (1.544, 55.9), 0.36217, -2.979e-01, 0, -5.213e+00, 0, 6.6251e+01, 0, -5.7948e+02, 0, -1.6682e+01, 0, -6.7329e+01, 0, -1.6948e+02),
    (5.206, 0.162, None, -89.661, -7.8011e-01, 0, -1.6406e+01, 0, 1.7737e+02, 0, -1.3188e+03, 0, -3.8414e+01, 0, -2.0392e+02, 0, -4.8574e+02),
    (-1.032, 0.19, (1.64, 23.3), -71.284, -1.2439e+01, 0, 2.0305e+02, 0, -2.7197e+03, 0, 2.13e+04, 0, -7.1868e+04, 0, -1.2992e+02, 0, -2.2742e+02),
    (7.143, 0.049, None, -3.7749, -4.9102e+00, 0, 3.2751e+01, 0, -1.7484e+02, 0, 1.0292e+03, 0, -2.069e+03, 0, -5.4423e-01, 0, 4.7398e+01),
    (3.499, 0.278, (1.535, 55.7), -13.094, 2.5313e+00, -6.3514e-02, -9.5235e+01, 8.6324e+00, 1.5624e+03, -3.3112e+01, -1.5957e+04, -2.1433e+02, 9.5165e+04, 7.5591e+02, -3.0279e+05, 5.6855e+03, 3.841e+05),
    (-0.891, 0.025, None, -34.395, -2.2225e+00, 9.2833e-01, 2.9664e+01, 2.4825e+00, -1.8263e+02, -1.0436e+00, 4.9381e+02, -5.1067e+00, -6.5131e+02, -1.8647e+01, 3.3213e+02, -9.9302e+00, 1.0331e+02),
    (0.6, 0.2, (1.544, 55.9), -1.3151, -7.1552e+00, -1.064e+00, 3.2872e+01, 3.8583e-01, -7.1978e+01, 1.7382e+00, 1.9622e+01, 3.5653e+00, 1.7004e+02, 2.2482e+00, -1.9781e+02, -9.2974e+00, 1.3075e+01),
    (0.375, 0.589, None, -4.1135, -3.5321e+00, 3.8674e-01, 1.4095e+01, -6.2086e-01, -4.585e+01, -5.1237e-01, 1.0311e+02, 8.4946e-01, -1.5343e+02, 1.9711e+00, 1.2996e+02, -1.2703e+00, -4.4791e+01),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop):
    lens = Optic("US8941933B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", 0.5)  # only paraxial focal lengths
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 1).paraxial.f2())}
for number, first in enumerate((2, 4, 6, 8), start=1):  # front surface
    element = build(ROWS[first - 1 : first + 1], 1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
print(json.dumps(out))
