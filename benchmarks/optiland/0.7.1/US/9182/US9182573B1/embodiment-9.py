"""US9182573B1/embodiment-9: miniature camera lens, 5 elements, 2.95 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.95 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.037, 0.4, (1.544, 55.9)),  # 1: stop
    (5.334, 0.22, None),
    (2.767, 0.22, (1.65, 21.4)),
    (2.06, 0.16, None),
    (31.855, 0.7, (1.533, 55.7)),  # 5
    (-1.771, 0.44, None),
    (-0.526, 0.24, (1.65, 21.4)),
    (-0.817, 0.03, None),
    (0.92, 0.76, (1.544, 55.9)),
    (1.147, 0.46, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.55, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.5419, 4.0202e-02, -3.68e-02, 1.5613e-01, -5.0707e-01, 6.746e-01, -3.7589e-01, 0.0),
    2: (-60.182, -4.8689e-02, -1.9251e-02, -3.3044e-02, -9.7264e-03, -4.3337e-02, 5.5646e-02, -6.3037e-02),
    3: (-2.0842, -2.8524e-01, 4.5101e-02, -2.7611e-03, -3.275e-01, 5.3572e-01, -3.5586e-01, 0.0),
    4: (2.09, -2.7711e-01, 5.8464e-02, -1.0321e-01, 6.7385e-02, -4.7758e-02, 5.7583e-03, 0.0),
    5: (-16.95, -6.5856e-02, -3.8264e-02, 6.7828e-03, -9.9494e-02, 1.3538e-01, -3.7764e-02, 0.0),
    6: (0.26936, -8.8641e-02, 4.9665e-02, -1.8866e-01, 2.9051e-01, -1.9191e-01, 5.1541e-02, 0.0),
    7: (-3.3791, -2.523e-01, 3.9259e-02, 1.4824e-01, 3.8491e-02, -1.3558e-01, 4.1699e-02, 0.0),
    8: (-3.1864, -1.281e-01, -2.3884e-02, 1.2446e-01, -1.6655e-02, -4.0954e-02, 1.4253e-02, 0.0),
    9: (-6.3322, -4.4426e-02, -2.0798e-02, 2.307e-03, 5.1414e-03, -2.433e-03, 3.2518e-04, 0.0),
    10: (-3.8045, -3.725e-02, -2.7155e-03, 3.4966e-03, -9.5975e-04, 1.0716e-04, -4.6907e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9182573B1/embodiment-9")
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
