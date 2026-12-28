"""US8345358B2/embodiment-8: miniature camera lens, 5 elements, 4.86 mm, f/2.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.86 / 2.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.7086, 0.5, (1.544, 55.9)),  # 1
    (1.41788, 1.462, None),
    (4.7016, 2.62, (1.634, 23.8)),
    (11.2616, 0.106, None),
    (INF, -0.005, None),  # 5: stop
    (7.1084, 2.8, (1.535, 56.3)),
    (-2.6949, -0.331, None),
    (INF, 0.431, None),
    (-3.1687, 0.311, (1.65, 21.4)),
    (-33.3333, 1.571, None),  # 10
    (14.3309, 2.628, (1.544, 55.9)),
    (-4.8949, 4.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 3.132, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.44609, -8.28025e-03, 4.52513e-04, -1.17873e-05, 0.0, 0.0),
    2: (-0.798147, -7.46351e-04, -1.33111e-03, 9.57534e-05, 2.42391e-05, -1.32131e-07),
    3: (2.5692, -5.04799e-04, -4.36487e-04, 1.8828e-04, -2.01837e-05, 0.0),
    4: (-13.7213, -1.63217e-02, 4.3437e-03, 3.33208e-03, -9.92868e-04, -2.24496e-11),
    6: (-83.9368, 4.89906e-03, -6.17631e-03, 7.36202e-03, -1.71591e-03, -2.24698e-11),
    7: (-5.24268, 9.007e-03, -1.06589e-02, 1.04105e-03, -6.59139e-05, -1.15313e-06),
    9: (-9.39193, 8.56411e-03, -1.39125e-02, 1.77615e-03, -2.11608e-04, -2.3193e-11),
    10: (-98.459, 8.76857e-03, -7.41694e-03, 1.77298e-03, -2.23783e-04, 1.3174e-05),
    11: (-40.3579, 1.84151e-03, -2.00081e-05, 2.07772e-05, -7.94085e-07, 0.0),
    12: (-2.80514, -4.39996e-04, 1.4196e-04, -2.79232e-06, 1.06458e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8345358B2/embodiment-8")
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
