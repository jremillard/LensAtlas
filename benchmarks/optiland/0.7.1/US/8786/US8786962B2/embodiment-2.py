"""US8786962B2/embodiment-2: miniature camera lens, 5 elements, 3.51 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.51 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.21, None),  # 1: stop
    (1.61506, 0.479, (1.544, 55.9)),
    (5.0174, 0.229, None),
    (3.5858, 0.24, (1.64, 23.3)),
    (1.84347, 0.16, None),  # 5
    (5.1562, 0.385, (1.544, 55.9)),
    (-2.72901, 0.368, None),
    (-0.74795, 0.28, (1.64, 23.3)),
    (-0.967, 0.155, None),
    (2.37773, 1.14, (1.544, 55.9)),  # 10
    (1.75901, 0.6, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.394, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.204445, -1.41905e-02, 5.18938e-02, -1.57521e-01, 2.12744e-01, -1.79604e-01, 1.00132e-02, 0.0),
    3: (-17.3519, -1.12004e-01, 1.0026e-01, -1.8573e-01, 4.56712e-02, 3.43907e-03, -1.43639e-02, 0.0),
    4: (-51.9844, -3.36761e-01, 3.87542e-01, -4.79941e-01, 2.73041e-01, -7.06358e-03, 9.19082e-03, 0.0),
    5: (-15.382, -1.89393e-01, 2.35298e-01, -1.6299e-01, 4.21936e-02, -6.04845e-03, 1.79638e-03, 0.0),
    6: (-32.8507, -7.43112e-02, -3.12917e-02, 1.72538e-01, -6.21268e-02, -2.77763e-01, 3.45269e-01, -1.53039e-01),
    7: (-8.59775, -2.152e-02, -8.67092e-02, 1.11515e-01, 2.56327e-02, -3.25574e-02, 5.10174e-05, 0.0),
    8: (-2.43972, 1.26509e-01, -3.98881e-01, 4.81619e-01, -1.41615e-01, -2.75331e-03, -1.04804e-02, 2.44226e-03),
    9: (-0.70772, 1.99509e-01, -1.14438e-01, 4.48622e-02, 6.27502e-02, -7.4289e-03, -2.1982e-02, 5.99811e-03),
    10: (-23.4893, -1.46016e-01, 4.54654e-02, -1.56447e-02, 2.74964e-03, 8.66152e-04, -5.56226e-05, -5.24432e-05),
    11: (-8.16902, -5.82103e-02, 1.93389e-02, -6.54035e-03, 1.34373e-03, -1.53336e-04, 7.16877e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8786962B2/embodiment-2")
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
