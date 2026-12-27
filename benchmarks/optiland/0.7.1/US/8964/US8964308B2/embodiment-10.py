"""US8964308B2/embodiment-10: miniature camera lens, 5 elements, 3.74 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.74 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.687, 0.955, (1.566, 61.1)),
    (-2.671, 0.03, None),
    (4.329, 0.23, (1.64, 23.3)),
    (1.621, 0.517, None),  # 5
    (-8.536, 0.443, (1.544, 55.9)),
    (-2.498, 0.293, None),
    (-0.794, 0.28, (1.64, 23.3)),
    (-1.071, 0.03, None),
    (1.912, 1.195, (1.544, 55.9)),  # 10
    (1.528, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.75101, -2.1798e-02, -1.7622e-02, -2.9988e-02, -2.2769e-03, 6.9496e-02, -6.4597e-02, 0.0),
    3: (-14.855, -9.9704e-02, 8.3973e-02, -7.5259e-02, -1.0867e-02, 2.1861e-02, -6.1056e-03, 0.0),
    4: (-69.828, -8.3356e-02, 1.3018e-01, 7.4606e-03, -1.2309e-01, 5.1983e-02, 9.7156e-04, 0.0),
    5: (-8.3041, -1.0843e-02, 1.0356e-02, 1.613e-01, -2.5639e-01, 1.5975e-01, -4.4114e-02, 0.0),
    6: (-14.886, -7.4455e-02, -5.2009e-02, 5.8971e-03, 1.4065e-02, 1.5835e-02, 6.0382e-02, -4.6933e-02),
    7: (2.1488, -2.2368e-02, -3.1207e-02, 2.2216e-02, 3.0842e-02, -3.3006e-03, -2.8976e-04, -8.8855e-04),
    8: (-4.0288, -5.882e-02, -1.7355e-02, 1.2075e-01, -4.8515e-02, -7.3336e-03, 2.8282e-03, 8.0661e-04),
    9: (-0.73259, 1.4515e-01, -4.1681e-02, 2.1201e-02, 9.6387e-03, -3.1665e-03, -2.5993e-03, 7.7494e-04),
    10: (-27.55, -1.2783e-01, 6.696e-02, -4.1213e-02, 2.1025e-02, -5.8949e-03, 8.2391e-04, -4.5935e-05),
    11: (-6.8891, -4.5536e-02, 1.906e-02, -7.9855e-03, 2.2535e-03, -3.9357e-04, 3.7212e-05, -1.4363e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8964308B2/embodiment-10")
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
