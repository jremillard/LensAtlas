"""US12782688B2/embodiment-6: ten-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

H = (1.656, 21.3)
A89 = (-0.590496, 2.664e-03, -3.393e-04, 2.137e-05, -7.212e-07, 1.211e-08, -8.299e-11, 0)
ROWS = [  # radius, thickness, glass, K, A4 to A16
    (INF, 1.19, (1.517, 64.2)),
    (4.343, 2.017, None),
    (INF, 0.138, None),
    (3182.6857, 3.3, H, -95, -1.074e-03, 2.328e-04, -8.653e-05, 1.599e-05, -1.612e-06, 8.008e-08, -1.462e-09),
    (-14.3152, 0.384, None, 0.391552, -1.07e-03, 3.485e-04, -1.117e-04, 1.824e-05, -1.58e-06, 6.485e-08, -8.511e-10),
    (INF, 0.773, None),
    (-9.8163, 1.628, (1.805, 25.5)),
    (179.7489, 0.005, (1.55, 43.9)),
    (179.7489, 2.164, (1.772, 49.6)),
    (-9.8497, -1.027, None),
    (INF, 1.077, None),
    (20.888, 2.926, (1.697, 55.5)),
    (-15.8651, 0.937, None),
    (39.544, 4.8, (1.544, 55.9), 46.3302, -4.089e-04, 5.087e-06, -7.997e-07, 2.843e-08, -5.217e-10, 0, 0),
    (-5.5645, 0.03, (1.485, 53.2), *A89),
    (-5.5645, 0.94, H, *A89),
    (-57.8092, 2.068, None, 86.7436, -1.09e-03, 9.176e-06, -2.347e-07, 3.962e-08, -1.63e-09, 2.07e-11, 0),
    (9.18, 1.8, H, -15.8591, -7.932e-04, -1.028e-04, 2.065e-06, 6.343e-08, -1.065e-09, -3.222e-11, 2.317e-13),
    (12.0974, 1.0, None, -25.3838, -3.769e-04, -9.514e-05, 4.261e-06, -4.613e-08, -1.624e-09, 7.472e-11, -1.125e-12),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 3.053, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop):
    lens = Optic("US12782688B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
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
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", 1.0)  # only paraxial focal lengths
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 6).paraxial.f2())}
FRONTS = {1: 1, 2: 4, 3: 7, 5: 9, 6: 12, 7: 14, 9: 16, 10: 18}  # element: front surface
for number, first in FRONTS.items():
    front, back = ROWS[first - 1 : first + 1]
    # Air behind the back surface, also where the element is cemented to the next one.
    element = build([front, (back[0], back[1], None, *back[3:])], 1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
print(json.dumps(out))
