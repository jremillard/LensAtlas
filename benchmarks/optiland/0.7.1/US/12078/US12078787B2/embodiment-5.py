"""US12078787B2/embodiment-5: telephoto lens, 6 elements, 19.08 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 19.08 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (63.613, 6.5, (1.534, 56)),  # 1
    (INF, 1.4, None),
    (INF, -0.312, None),  # 3: stop
    (6.503, 1.196, (1.545, 56.1)),
    (238.44, 0.311, None),  # 5
    (15.46, 1.047, (1.544, 56)),
    (-1595.098, 0.082, None),
    (14.078, 1.232, (1.639, 23.5)),
    (3.919, 1.925, None),
    (-3.338, 1.547, (1.544, 56)),  # 10
    (-3.566, 0.1, None),
    (16.231, 0.531, (1.66, 20.4)),
    (20.701, 9.295, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.86, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.403, -1.2551e-04, 5.5398e-05, -8.9933e-06, 9.0455e-07, -4.1388e-08, 1.128e-09),
    5: (24.323, -5.3884e-04, -7.9339e-05, 4.9742e-05, -7.0172e-06, 4.3128e-07, -1.0019e-08),
    6: (-2.7666, 9.3962e-04, -7.0732e-04, 2.0438e-04, -2.4948e-05, 1.3154e-06, -2.6019e-08),
    7: (99.0, 6.4693e-04, -2.3541e-04, 6.0923e-05, -9.1026e-06, 5.737e-07, -1.3233e-08),
    8: (-46.153, -2.5917e-03, 1.0531e-03, -3.3516e-04, 5.1761e-05, -3.7267e-06, 1.0334e-07),
    9: (-0.66963, -4.9599e-03, 1.5931e-03, -5.9486e-04, 1.1528e-04, -1.0144e-05, 3.3322e-07),
    10: (-0.033982, 7.2763e-03, 1.7652e-04, -2.8134e-04, 8.3364e-05, -9.3557e-06, 3.9083e-07),
    11: (-2.4681, 2.2431e-03, -5.4235e-04, 2.7979e-05, 1.2955e-05, -2.0166e-06, 8.409e-08),
    12: (19.424, -7.4115e-03, 8.941e-04, -9.5519e-05, 1.2273e-05, -1.1376e-06, 3.8454e-08),
    13: (-13.999, -1.0704e-02, 1.9258e-03, -2.8674e-04, 3.2918e-05, -2.2422e-06, 6.2915e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12078787B2/embodiment-5")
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
