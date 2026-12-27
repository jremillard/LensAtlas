"""US8339718B1/embodiment-4: miniature camera lens, 5 elements, 4.12 mm, f/2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.12 / 2.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.87246, 0.533, (1.544, 55.9)),  # 1
    (-8.8172, 0.002, None),
    (INF, 0.091, None),  # 3: stop
    (-6.086, 0.264, (1.64, 23.3)),
    (71.4286, 0.673, None),  # 5
    (-3.7449, 0.368, (1.64, 23.3)),
    (52.6316, 0.243, None),
    (3.9405, 1.087, (1.544, 55.9)),
    (-1.04165, 0.275, None),
    (-0.96436, 0.345, (1.544, 55.9)),  # 10
    (8.5179, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.33718, 4.0169e-03, 5.19565e-03, -5.20229e-02, 4.52589e-02, -3.36566e-02, 5.15176e-03, 0.0),
    2: (-1.0, -4.385e-02, 6.97735e-02, -6.80629e-02, -5.34099e-02, 1.18791e-01, -5.35846e-02, 0.0),
    4: (-4.4304, -3.07207e-02, 1.71776e-01, -2.80765e-01, 2.112e-01, -1.07113e-01, 8.38942e-02, 0.0),
    5: (-1.0, -3.34876e-02, 4.85494e-02, -9.24214e-02, -1.36316e-02, 3.27215e-02, 4.06114e-03, 0.0),
    6: (-10.0, -2.81798e-01, 1.0328e-01, -9.65794e-02, 7.41622e-02, -2.50721e-02, 5.01604e-04, 0.0),
    7: (-1.0, -2.954e-01, 2.0915e-01, -1.20586e-01, 6.21327e-02, -4.88612e-03, -2.40111e-03, 0.0),
    8: (-1.0, -1.76705e-01, 7.8497e-02, 8.55008e-03, -1.94101e-02, 6.47621e-03, -7.58818e-04, 0.0),
    9: (-0.775792, 1.16815e-01, -3.64736e-02, 3.45758e-02, -1.11108e-02, 1.22317e-03, -3.81004e-06, -8.16383e-07),
    10: (-1.42147, 1.06022e-01, -4.01396e-02, 8.24537e-03, -6.10398e-04, 4.36161e-05, -3.1554e-06, 4.19184e-07),
    11: (-1.0, -1.12677e-02, -6.8648e-03, 1.43651e-03, -3.19004e-05, -2.09879e-05, -7.67466e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8339718B1/embodiment-4")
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
