"""US10386605B2/embodiment-5: camera lens, 5 elements, 10 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.79, None),  # 1: stop
    (2.449, 1.948, (1.544, 55.9)),
    (157.474, 0.377, None),
    (-2.277, 0.451, (1.66, 20.4)),
    (-7.114, 0.162, None),  # 5
    (8.809, 0.614, (1.66, 20.4)),
    (26.931, 0.268, None),
    (-3.197, 0.724, (1.66, 20.4)),
    (-3.151, 0.392, None),
    (-25.723, 0.445, (1.544, 55.9)),  # 10
    (15.559, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 3.756, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.34825, -3.154e-03, 2.8498e-04, -5.3145e-04, 1.4765e-04, -2.3018e-05, 0.0),
    3: (-99.0, 3.2221e-02, -8.6956e-03, -6.3796e-03, 5.5828e-03, -9.2421e-04, 0.0),
    4: (-16.707, 1.1728e-01, -1.2785e-01, 6.2301e-02, -1.2241e-02, 3.0213e-04, 0.0),
    5: (-56.125, 3.3728e-01, -4.3295e-01, 3.4406e-01, -1.8195e-01, 6.4051e-02, -1.0436e-02),
    6: (31.153, 7.8446e-02, -2.2635e-01, 2.3119e-01, -1.4772e-01, 5.8334e-02, -9.5736e-03),
    7: (18.397, -3.1844e-02, -3.3216e-02, 7.9509e-02, -5.3637e-02, 1.2629e-02, 0.0),
    8: (-6.2153, 4.8784e-02, -6.5104e-02, 1.2279e-01, -1.0368e-01, 3.8244e-02, -5.2081e-03),
    9: (-4.1401, 2.4205e-02, -2.5368e-02, 4.9285e-02, -4.1534e-02, 1.5078e-02, -1.9137e-03),
    10: (89.439, -1.1385e-01, 7.6606e-03, 3.2033e-02, -3.2357e-02, 1.1318e-02, -1.1833e-03),
    11: (75.519, -1.0901e-01, 3.2419e-02, -6.1525e-03, -2.7516e-03, 1.5909e-03, -2.2988e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10386605B2/embodiment-5")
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
