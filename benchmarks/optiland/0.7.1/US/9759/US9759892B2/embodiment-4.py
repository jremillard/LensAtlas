"""US9759892B2/embodiment-4: wide-angle lens, 5 elements, 3.35 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.35 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.549, 0.895, (1.544, 56)),  # 1
    (2.31, 1.779, None),
    (-26.143, 2.436, (1.584, 28.2)),
    (-9.647, 0.816, None),
    (-7.386, 0.798, (1.544, 56)),  # 5
    (-6.287, -0.123, None),
    (INF, 0.722, None),  # 7: stop
    (3.248, 4.274, (1.544, 56)),
    (-2.282, 0.128, None),
    (-1.756, 0.505, (1.66, 20.4)),  # 10
    (-3.982, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.0, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 1.969, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 3.0929e-03, -4.054e-04, 1.9478e-05, -3.4127e-07, -1.8707e-11),
    2: (-0.73229, 1.352e-02, 4.7611e-04, 4.2899e-04, -5.6233e-05, 4.342e-18),
    3: (-99.0, 5.0926e-03, 7.4164e-04, -1.7611e-04, -1.4492e-05, 0.0),
    4: (-99.0, 1.5119e-02, 5.5886e-03, -1.672e-03, 1.2146e-04, 0.0),
    5: (-44.13, 3.216e-02, -2.5613e-03, -1.5003e-04, 8.1511e-05, 0.0),
    6: (1.93, -2.1314e-03, 9.2143e-04, -3.2448e-04, 9.6002e-05, 0.0),
    8: (-4.4636, -3.5187e-03, 5.8248e-04, -1.4012e-04, -9.3724e-06, 0.0),
    9: (-0.83417, 1.9718e-03, 9.0408e-04, -2.6245e-04, 2.6079e-05, 0.0),
    10: (-0.68637, 2.8361e-02, -2.0986e-03, 1.4298e-05, 2.9642e-05, 0.0),
    11: (-1.0, 1.9935e-02, -2.3727e-03, 1.6118e-04, -3.8538e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9759892B2/embodiment-4")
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
