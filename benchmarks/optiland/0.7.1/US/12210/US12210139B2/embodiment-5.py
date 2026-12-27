"""US12210139B2/embodiment-5: wide-angle lens, 10 elements, 6.26 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.26 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (250.0, 0.933, (1.806, 40.7)),  # 1
    (6.1539, 2.06, None),
    (89.0586, 2.021, (2.001, 25.4)),
    (-9.788, -0.319, None),
    (INF, 0.61, None),  # 5: stop
    (-7.2315, 2.083, (1.749, 35)),
    (12.458, 0.005, (1.514, 38.8)),
    (12.458, 4.77, (1.613, 58.6)),
    (-7.2968, 0.1, None),
    (32.9179, 2.908, (1.729, 54.7)),  # 10
    (-15.9672, -1.054, None),
    (INF, 1.154, None),
    (14.9149, 4.697, (1.729, 54.7)),
    (-9.7571, 0.005, (1.514, 38.8)),
    (-9.7571, 0.8, (2.001, 25.4)),  # 15
    (10.2765, 1.294, None),
    (10.8936, 5.07, (1.772, 49.6)),
    (36.2421, 1.0, None),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 0.963, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-99.0, 2.54279e-03, -1.75851e-04, 7.954e-06, -1.81525e-07, 1.39344e-09),
    2: (-0.893978, 4.3388e-03, -5.37005e-05, -7.5059e-06, 1.71748e-06, -4.93481e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 10, 7: 13, 9: 15, 10: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210139B2/embodiment-5")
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
