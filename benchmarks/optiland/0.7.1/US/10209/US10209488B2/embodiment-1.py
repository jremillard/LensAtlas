"""US10209488B2/embodiment-1: wide-angle lens, 5 elements, 2.35 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.35 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.744, 0.317, (1.545, 56)),  # 1
    (INF, 0.813, None),
    (INF, -0.031, None),  # 3: stop
    (2.836, 0.957, (1.544, 56)),
    (-1.408, 0.035, None),  # 5
    (2.324, 0.208, (1.66, 20.4)),
    (1.309, 0.603, None),
    (-2.573, 0.678, (1.544, 56)),
    (-0.963, 0.253, None),
    (2.791, 0.518, (1.614, 26)),  # 10
    (0.87, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.1708, 3.0262e-01, -2.1655e-01, 1.4663e-01, -6.4036e-02, 1.5211e-02, -1.7199e-03, 0.0),
    2: (-90.0, 3.7915e-01, -1.7021e-01, 1.3242e-01, -5.2829e-02, 1.4799e-01, -1.0437e-01, 0.0),
    4: (-51.004, 2.7078e-01, -6.0542e-01, 8.6023e-01, -6.1089e-01, -3.3892e-01, 0.0, 0.0),
    5: (-1.0043, 7.0805e-02, -3.3054e-01, 6.8644e-01, -8.6665e-01, 3.1945e-01, 0.0, 0.0),
    6: (2.1557, -2.9314e-01, 8.6614e-02, 2.4265e-01, -7.9007e-01, 8.4712e-01, -3.8143e-01, 0.0),
    7: (-1.3943, -3.3125e-01, 4.6043e-01, -5.1962e-01, 3.9193e-01, -1.6811e-01, 2.8977e-02, 0.0),
    8: (2.4823, 9.9953e-02, -2.1702e-01, 3.3594e-01, -9.8778e-02, -1.4036e-01, 1.2538e-01, -3.1301e-02),
    9: (-1.2567, 7.9311e-02, -4.8876e-02, -1.3484e-01, 2.8458e-01, -1.8456e-01, 5.1294e-02, -5.4937e-03),
    10: (-90.0, -1.1726e-01, -2.8947e-02, 8.5574e-02, -6.0654e-02, 2.0489e-02, -3.276e-03, 1.9728e-04),
    11: (-6.0733, -9.4628e-02, 4.2183e-02, -1.3023e-02, 2.3495e-03, -2.2114e-04, 6.0509e-06, 2.99e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209488B2/embodiment-1")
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
