"""US10288845B2/embodiment-7: camera lens, 5 elements, 11.99 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.99 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.868, None),  # 1: stop
    (3.158, 2.419, (1.545, 56)),
    (-8.724, 0.05, None),
    (-7.901, 0.35, (1.639, 23.3)),
    (6.287, 0.875, None),  # 5
    (-7.169, 0.35, (1.614, 26)),
    (-100.0, 0.05, None),
    (4.157, 0.599, (1.671, 19.3)),
    (10.971, 2.305, None),
    (-19.432, 0.35, (1.544, 56)),  # 10
    (11.943, 0.584, None),
    (INF, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.144, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20497, -2.3163e-04, 1.3299e-04, -1.226e-04, 2.8417e-05, -3.5195e-06, 0.0, 0.0),
    3: (-7.635, -2.3388e-03, 4.4812e-03, -1.8423e-03, 2.8068e-04, -1.5199e-05, 0.0, 0.0),
    4: (4.5647, 2.5381e-02, -8.2169e-03, 2.5528e-03, -4.6718e-04, 4.0948e-05, 0.0, 0.0),
    5: (-84.617, 7.7248e-02, -4.0452e-02, 1.5026e-02, -3.1587e-03, 3.5156e-04, 0.0, 0.0),
    6: (11.656, 1.3984e-01, -1.2489e-01, 5.905e-02, -1.8803e-02, 4.094e-03, -4.2394e-04, 0.0),
    7: (99.0, 1.8735e-01, -2.1946e-01, 1.3386e-01, -4.8671e-02, 9.8759e-03, -8.6269e-04, 0.0),
    8: (3.8365, 1.6616e-02, -7.7502e-02, 7.1079e-02, -3.0758e-02, 6.5637e-03, -5.828e-04, 0.0),
    9: (37.413, -4.6476e-02, 3.2623e-02, -2.1183e-02, 1.5394e-02, -7.0767e-03, 1.6485e-03, -1.5751e-04),
    10: (10.202, -1.2104e-01, 3.5279e-02, -8.7582e-03, -3.2975e-03, 3.9263e-03, -1.3808e-03, 1.7146e-04),
    11: (-92.216, -1.0754e-01, 4.542e-02, -2.1198e-02, 7.5233e-03, -1.6959e-03, 1.983e-04, -8.0242e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288845B2/embodiment-7")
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
