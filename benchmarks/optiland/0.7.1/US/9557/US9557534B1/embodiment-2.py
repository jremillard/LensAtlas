"""US9557534B1/embodiment-2: wide-angle lens, 6 elements, 3.62 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.62 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.246, 0.567, (1.544, 55.9)),  # 1
    (1.677, 1.799, None),
    (-68.154, 1.597, (1.583, 30.2)),
    (-11.64, 0.24, None),
    (INF, -0.08, None),  # 5: stop
    (2.473, 1.122, (1.544, 55.9)),
    (-2.571, 0.1, None),
    (-58.401, 0.33, (1.65, 21.5)),
    (2.695, 0.579, None),
    (-319.241, 0.777, (1.544, 55.9)),  # 10
    (-3.438, 1.558, None),
    (-3.862, 0.669, (1.544, 55.9)),
    (10.122, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.221, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.39868, -4.716e-03, -8.1923e-04, 6.0939e-05, -2.0489e-07, 0.0, 0.0, 0.0),
    2: (-0.72384, 6.7133e-03, -1.4476e-03, 3.8594e-04, -2.3776e-05, -2.9359e-05, 0.0, 0.0),
    3: (-90.0, -1.2107e-02, -1.281e-03, -1.1348e-03, 2.9488e-04, -4.8561e-06, 0.0, 0.0),
    4: (20.791, -2.8918e-02, 2.1244e-02, -1.145e-02, 4.188e-03, -8.3979e-05, 0.0, 0.0),
    6: (0.72192, -2.8353e-02, 2.3906e-02, -2.0657e-02, 8.9468e-03, -1.4562e-03, 0.0, 0.0),
    7: (-1.2876, 1.1063e-02, -3.4316e-03, -7.7383e-03, 2.1084e-03, 9.6965e-04, 0.0, 0.0),
    8: (90.0, -1.1093e-01, 1.1344e-01, -1.0493e-01, 5.0264e-02, -1.1612e-02, 1.2745e-03, 0.0),
    9: (-14.01, -3.4658e-02, 6.4304e-02, -4.9486e-02, 2.2461e-02, -5.4251e-03, 5.7687e-04, 0.0),
    10: (-84.057, -4.1435e-02, 7.0107e-03, -4.9066e-03, 2.2227e-04, 6.2619e-04, -1.0882e-04, 0.0),
    11: (2.5307, -1.5288e-02, 6.1363e-03, -8.7534e-03, 6.6392e-03, -2.5811e-03, 4.4902e-04, 0.0),
    12: (0.14788, -4.2799e-02, 1.7375e-03, 1.6651e-03, -3.9255e-04, 7.1943e-05, -7.6796e-06, 3.0704e-07),
    13: (-57.47, -4.2569e-03, -6.211e-03, 2.3802e-03, -5.0751e-04, 6.1666e-05, -4.0024e-06, 1.0864e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557534B1/embodiment-2")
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
