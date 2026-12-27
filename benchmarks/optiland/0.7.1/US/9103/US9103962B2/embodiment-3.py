"""US9103962B2/embodiment-3: wide-angle lens, 6 elements, 2.96 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 2.96 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2739.97, 0.873, (1.535, 56.3)),  # 1
    (3.0, 2.598, None),
    (-1.486, 0.5, (1.535, 56.3)),
    (-1.714, -0.17, None),
    (INF, 0.522, None),  # 5
    (6.796, 2.196, (1.535, 56.3)),
    (-4.079, -0.024, None),
    (INF, 0.124, None),  # 8: stop
    (10.801, 2.89, (1.62, 60.3)),
    (-3.004, 0.214, None),  # 10
    (-1.7, 0.744, (1.634, 23.8)),
    (-27.625, 0.1, None),
    (3.167, 1.133, (1.535, 56.3)),
    (163.218, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.1, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.495, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 2.2827e-02, -4.3687e-03, 6.0361e-04, -6.1039e-05, 4.1757e-06, -1.6285e-07, 2.6863e-09),
    2: (-0.27487, 2.9426e-02, 2.6011e-03, -4.4982e-03, 1.8468e-03, -4.5226e-04, 5.8987e-05, -3.0171e-06),
    3: (-3.5758, -1.9675e-04, 7.5312e-03, -7.92e-03, 3.9663e-03, -9.7327e-04, 1.1708e-04, -5.5869e-06),
    4: (-6.8497, 1.2227e-02, 1.0629e-02, -9.8785e-03, 4.8238e-03, -1.1799e-03, 1.6254e-04, -1.0672e-05),
    6: (4.744, 7.5666e-02, -8.2846e-02, 6.0877e-02, -3.0209e-02, 9.324e-03, -1.5964e-03, 1.1476e-04),
    7: (-25.69, -3.5763e-02, 2.4671e-03, 1.3892e-02, -1.3405e-02, 5.7217e-03, -1.1475e-03, 8.2737e-05),
    11: (-4.7365, -9.6618e-03, -2.5826e-02, 3.4039e-02, -2.686e-02, 1.2027e-02, -2.8399e-03, 2.7634e-04),
    12: (18.831, 5.4111e-02, -3.2113e-02, 1.907e-02, -8.7459e-03, 2.6649e-03, -4.5837e-04, 3.3067e-05),
    13: (-8.7738, -1.3526e-02, 9.508e-03, -6.4841e-03, 2.5277e-03, -5.1473e-04, 5.4914e-05, -2.5346e-06),
    14: (11.558, -2.1479e-02, 1.0032e-02, -5.7302e-03, 2.0256e-03, -4.3325e-04, 5.4301e-05, -2.9586e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9103962B2/embodiment-3")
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
