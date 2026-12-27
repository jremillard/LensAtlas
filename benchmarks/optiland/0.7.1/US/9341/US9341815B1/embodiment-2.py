"""US9341815B1/embodiment-2: miniature camera lens, 3 elements, 1.99 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.99 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.952, 0.572, (1.528, 55.7)),  # 1
    (-71.643, 0.002, None),
    (INF, 0.274, None),  # 3: stop
    (-0.869, 0.603, (1.528, 55.7)),
    (-0.312, 0.035, None),  # 5
    (-1.214, 0.283, (1.631, 21.5)),
    (0.67, 0.3, None),
    (INF, 0.3, (1.511, 64.2)),
    (INF, 0.261, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.20585, -2.0225e-02, -7.7181e-02, -1.0311e-01, -1.1378e+00, -3.0309e+00, -8.7068e-01, 4.965e+00),
    2: (-90.0, -2.9746e-01, -1.3164e+00, 3.8863e+00, -1.8311e+01, 8.316e+01, -2.069e-08, -8.4984e-09),
    4: (1.9219, -5.9521e-01, -2.6354e+00, 5.9104e+01, -7.4996e+02, 4.2192e+03, -6.8951e+03, 6.6018e-09),
    5: (-4.5663, -4.5232e+00, 4.487e+01, -3.7328e+02, 1.9331e+03, -5.8282e+03, 9.3693e+03, -6.0937e+03),
    6: (-84.382, -1.4139e+00, 7.9114e+00, -7.4114e+01, 3.8321e+02, -1.0423e+03, 1.408e+03, -7.3866e+02),
    7: (-14.82, -8.5871e-01, 1.636e+00, -3.9217e+00, 7.1303e+00, -8.1344e+00, 4.6997e+00, -9.5481e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341815B1/embodiment-2")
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
