"""US8743486B2/embodiment-5: miniature camera lens, 3 elements, 3.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.3 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.285, 0.533, (1.566, 61.1)),  # 1
    (5.487, 0.05, None),
    (INF, 0.586, None),  # 3: stop
    (2.963, 0.3, (1.544, 55.9)),
    (2.905, 0.246, None),  # 5
    (-6.969, 1.5, (1.65, 21.4)),
    (4.301, 0.2, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.171, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.40889, -1.6026e-02, 3.9549e-02, -1.8814e-01, -1.4624e-01, 8.3796e-01, -9.0424e-01),
    2: (5.0, -5.5143e-02, -1.1392e-01, 1.4303e-02, 2.969e-01, -1.2189e+00, 3.8979e-01),
    4: (-20.0, -1.9045e-01, 1.514e-01, -5.5467e-01, 2.421e-01, 7.8006e-02, -1.4776e+00),
    5: (-20.0, -3.1535e-01, 1.7695e-01, -2.4023e-01, -1.5992e-01, -1.8752e-01, -4.4441e-01),
    6: (50.0, -3.4277e-01, -7.2008e-04, -4.4333e-01, 5.6095e-01, 3.0095e-01, -2.051e+00),
    7: (1.4798, -7.5788e-02, -1.3851e-03, -1.514e-03, 9.6256e-05, 3.1423e-04, -6.5898e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743486B2/embodiment-5")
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
