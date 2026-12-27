"""US9857564B2/embodiment-2: camera lens, 6 elements, 3.142 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.142 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.79571753, 7.977, (1.497, 81.61)),  # 1
    (16.5032441, 5.738, None),
    (81.81332063, 4.731, (1.723, 37.99)),
    (8.917013206, 6.526, None),
    (-16.31990429, 29.055, (1.565, 54.5)),  # 5
    (-13.44374771, 1.601, None),
    (INF, 0.217, None),  # 7: stop
    (9.514743494, 11.856, (1.497, 81.61)),
    (-17.54741064, 0.05, None),
    (-64.29834269, 1.201, (1.661, 20.4)),  # 10
    (7.656746036, 0.05, None),
    (7.480703945, 7.137, (1.497, 81.61)),
    (-18.63421507, 0.6, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 1.574, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.840407, -1.849545e-04, -1.719081e-06, -3.738848e-09, -5.820017e-11),
    6: (-3.203636, -9.850446e-05, 5.34376e-07, -2.246461e-09, 4.831461e-12),
    10: (50.0, -3.302623e-04, -1.454056e-05, 3.043141e-07, -2.198225e-09),
    11: (0.2479092, -8.171152e-05, -1.433917e-05, 1.94726e-07, 4.551927e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857564B2/embodiment-2")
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
