"""US11480757B2/embodiment-12: telephoto lens, 3 elements, 29.33 mm, f/3.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 29.33 / 3.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.513, 2.665, (1.714, 38.9)),  # 1
    (-9.468, 0.047, None),
    (-11.219, 0.534, (1.722, 29.2)),
    (8.993, 1.103, None),
    (-7.917, 0.9, (1.722, 29.2)),  # 5
    (-8.786, -0.116, None),
    (INF, 5.116, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 9.611, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.085433, -1.9255e-04, 3.4202e-07, -1.7115e-06, 1.569e-07, -1.1743e-08, 3.1872e-10, 0.0),
    2: (0.0, -1.275e-03, 3.9392e-04, -3.6855e-05, 2.5307e-06, -1.2345e-07, 3.7605e-09, -4.957e-11),
    3: (0.0, -7.231e-04, 1.5695e-04, -2.8508e-06, 3.0223e-08, 0.0, 0.0, 0.0),
    4: (0.0, 4.0399e-04, -3.0345e-04, 8.2083e-06, -3.419e-08, 0.0, 0.0, 0.0),
    5: (0.0, 5.6815e-04, -1.4298e-04, 2.096e-05, -7.0051e-07, 0.0, 0.0, 0.0),
    6: (0.0, 9.3304e-04, -7.576e-05, 2.7999e-05, -8.6447e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11480757B2/embodiment-12")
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
