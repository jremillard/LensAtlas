"""US10203486B2/embodiment-4: miniature camera lens, 6 elements, 3.648 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.648 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.07004023, 2.058, (1.544, 55.96)),  # 1
    (3.896900639, 5.781, None),
    (-25.71255236, 12.374, (1.643, 22.47)),
    (-36.40204832, 0.533, None),
    (24.28424239, 3.718, (1.515, 56.55)),  # 5
    (-8.206970254, 1.285, None),
    (INF, 0.593, None),  # 7: stop
    (13.04415561, 3.218, (1.544, 55.96)),
    (-6.573676625, 0.533, None),
    (-18.51981084, 1.067, (1.643, 22.47)),  # 10
    (3.835952526, 0.686, None),
    (5.607313799, 3.857, (1.544, 55.96)),
    (-18.81189917, 2.133, None),
    (INF, 1.067, (1.517, 64.13)),
    (INF, 1.063, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-84.74711, 1.047757e-05, -1.208722e-07, -4.31422e-10),
    2: (-0.5083724, -6.054211e-04, 8.785262e-06, -2.152303e-07),
    3: (5.615914, -5.135931e-04, -4.440524e-07, 1.996535e-07),
    4: (-10.28164, 3.48009e-04, 2.294263e-05, -4.385769e-07),
    5: (-26.61387, 9.780979e-04, 1.268309e-05, -1.871171e-07),
    6: (-6.200252, -5.372902e-04, 1.821859e-05, 1.48827e-07),
    8: (-13.76108, 3.784874e-05, -7.383853e-05, 5.079148e-07),
    9: (-6.85713, -2.169339e-03, 5.051261e-05, -2.852759e-07),
    10: (-71.19537, -3.096646e-03, 1.574437e-04, -9.783587e-07),
    11: (-0.5402038, -3.801643e-03, 8.539867e-06, -4.364404e-07),
    12: (-0.01186561, -1.669871e-04, -2.357106e-05, 5.942806e-07),
    13: (-75.58545, -1.252394e-03, 1.398975e-04, 5.564853e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10203486B2/embodiment-4")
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
