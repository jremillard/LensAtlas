"""US12493168B2/embodiment-5: wide-angle lens, 7 elements, 2.1 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.1 / 1.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.8995, 1.05, (1.804, 46.6)),  # 1
    (6.0243, 5.053, None),
    (-26.3056, 0.7, (1.804, 46.6)),
    (6.7583, 1.243, None),
    (16.8868, 2.6, (1.904, 31.4)),  # 5
    (-20.6908, 0.1, None),
    (INF, 9.047, (1.847, 23.8)),
    (INF, 1.226, None),
    (INF, -0.477, None),  # 9: stop
    (3.0094, 1.168, (1.544, 56)),  # 10
    (-6.5579, 0.186, None),
    (11.1172, 0.45, (1.66, 20.4)),
    (2.8572, 0.628, None),
    (INF, 0.5, None),
    (4.3789, 1.669, (1.592, 60.6)),  # 15
    (-333.334, 1.7, None),
    (8.3537, 0.558, (1.587, 28.3)),
    (4.0877, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.267, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    10: (-0.524607, 2.759421e-03, 1.808033e-03, -1.976727e-03, 1.443476e-03, -5.680327e-04, 1.17111e-04, -9.818452e-06, 0.0, 0.0, 0.0),
    11: (7.77247, -3.444727e-03, 2.65295e-02, -2.273539e-02, 1.207371e-02, -3.906553e-03, 7.054438e-04, -5.417026e-05, 0.0, 0.0, 0.0),
    12: (1.98943, -6.815394e-02, 6.238607e-02, -4.265255e-02, 2.067263e-02, -6.530466e-03, 1.187054e-03, -9.363331e-05, 0.0, 0.0, 0.0),
    13: (0.765711, -7.603557e-02, 4.778712e-02, -2.579084e-02, 8.823986e-03, -7.530661e-04, -7.985303e-04, 3.745347e-04, -6.823472e-05, 4.609224e-06, 0.0),
    15: (0.0, -7.392413e-03, 8.156135e-04, 1.850918e-04, -2.354951e-04, 9.45064e-05, -2.063132e-05, 2.418197e-06, -1.187875e-07, 0.0, 0.0),
    16: (-99.0, -6.241191e-05, -1.208618e-03, 1.619589e-03, -1.064319e-03, 4.498858e-04, -1.286992e-04, 2.491304e-05, -3.133469e-06, 2.319328e-07, -7.663113e-09),
    17: (-33.112, -2.059698e-02, -8.406618e-03, 3.102643e-03, -1.042327e-04, -2.217964e-04, 7.691223e-05, -1.281103e-05, 1.188681e-06, -5.808027e-08, 1.138265e-09),
    18: (-1.61817, -4.543971e-03, -1.690376e-02, 9.116519e-03, -2.870591e-03, 6.049058e-04, -8.794044e-05, 8.716687e-06, -5.618182e-07, 2.118139e-08, -3.537692e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 10, 5: 12, 6: 15, 7: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12493168B2/embodiment-5")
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
