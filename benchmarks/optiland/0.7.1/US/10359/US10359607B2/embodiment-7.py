"""US10359607B2/embodiment-7: camera lens, 5 elements, 4.7 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.7 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.045, 0.423, (1.545, 56.1)),  # 1
    (3.962, 1.063, None),
    (INF, 0.069, None),  # 3: stop
    (9.317, 2.043, (1.729, 54.7)),
    (-3.099, 0.04, None),  # 5
    (10.062, 0.573, (1.639, 23.3)),
    (2.924, 0.554, None),
    (-40.675, 1.81, (1.804, 46.5)),
    (-4.346, 0.838, None),
    (5.098, 0.931, (1.639, 23.3)),  # 10
    (1.937, 0.7, None),
    (INF, 0.27, (1.517, 64.2)),
    (INF, 0.42, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (5.7866, 3.3665e-02, 5.0629e-03, -3.8695e-03, 1.4875e-03, -1.392e-04, 0.0, 0.0),
    2: (6.3864, 4.1485e-02, 2.2799e-02, -2.1916e-02, 1.1589e-02, -1.5205e-03, 0.0, 0.0),
    6: (20.65, -3.8669e-02, 2.5928e-02, -1.9201e-02, 9.4567e-03, -2.4788e-03, 2.6182e-04, 0.0),
    7: (0.080748, -4.6308e-02, 2.6319e-02, -1.3971e-02, 5.0911e-03, -1.0109e-03, 8.3455e-05, 0.0),
    10: (-5.8066, -6.8113e-02, 1.723e-02, -5.2225e-03, 1.2826e-03, -2.2048e-04, 2.2285e-05, -9.2896e-07),
    11: (-5.4977, -2.8941e-02, 6.3891e-03, -1.1188e-03, 1.3257e-04, -1.0313e-05, 4.6884e-07, -9.0329e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10359607B2/embodiment-7")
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
