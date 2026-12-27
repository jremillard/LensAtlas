"""US11480757B2/embodiment-1: telephoto lens, 3 elements, 28.23 mm, f/3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 28.23 / 3.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.541, 1.709, (1.584, 28.2)),  # 1
    (15.975, 0.06, None),
    (8.887, 0.553, (1.65, 21.5)),
    (3.741, 1.326, None),
    (14.695, 0.9, (1.81, 40.9)),  # 5
    (193.424, 0.03, None),
    (INF, 5.0, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 9.835, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0627, -1.3161e-04, 1.5293e-07, -4.8187e-06, 4.6481e-07, -3.0004e-08, 1.5948e-09, -4.1036e-11),
    2: (-20.057, -4.5068e-03, 1.436e-03, -2.5597e-04, 2.549e-05, -1.4345e-06, 4.2849e-08, -5.3363e-10),
    3: (0.07856, -4.1303e-03, 1.0869e-03, -1.9981e-04, 2.0669e-05, -1.1879e-06, 3.4707e-08, -3.8851e-10),
    4: (-0.040977, -2.4875e-04, -2.8403e-04, -1.0592e-04, 2.9615e-05, -3.5437e-06, 2.0393e-07, -4.8103e-09),
    5: (-1.278, 1.7967e-03, -1.1273e-04, -9.5972e-05, 2.1512e-05, -2.1464e-06, 1.0941e-07, -2.2889e-09),
    6: (-99.0, 1.0398e-03, -1.5121e-04, -4.5258e-05, 1.1965e-05, -1.2727e-06, 6.8595e-08, -1.5191e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-1")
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
