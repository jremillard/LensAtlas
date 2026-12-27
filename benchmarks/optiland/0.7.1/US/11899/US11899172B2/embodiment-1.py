"""US11899172B2/embodiment-1: miniature camera lens, 5 elements, 3.82 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 3.82 / 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.233, 0.301, (1.656, 18.4)),  # 1
    (-1.737, 0.532, None),
    (INF, -0.512, None),  # 3: stop
    (1.998, 0.55, (1.656, 18.4)),
    (1.609, 0.775, None),  # 5
    (4.752, 0.684, (1.656, 18.4)),
    (-6.625, 1.072, None),
    (-1.452, 0.362, (1.656, 18.4)),
    (-1.354, 0.047, None),
    (INF, 0.167, None),  # 10
    (4.026, 0.688, (1.656, 18.4)),
    (1.963, 0.7, None),
    (INF, 0.145, (1.508, 64.2)),
    (INF, 0.228, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, 7.9877e-02, -5.2454e-02, 4.6078e-02, -2.0837e-02, 5.1647e-03, -6.5856e-04, 3.2819e-05, 0.0, 0.0),
    2: (-1.0, 1.3146e-01, -1.0523e-01, 1.1069e-01, -7.9833e-02, 4.2526e-02, -1.5868e-02, 3.7749e-03, -4.927e-04, 2.5596e-05),
    4: (-1.1735, -4.0402e-02, 2.6238e-02, -4.7845e-03, -6.1209e-03, 6.6113e-03, -3.2431e-03, 8.4087e-04, -9.4447e-05, 0.0),
    5: (-8.4712, 2.2268e-02, -4.2252e-02, 4.3379e-02, -3.032e-02, 1.2503e-02, -2.7929e-03, 2.4609e-04, 0.0, 0.0),
    6: (0.0, -1.9547e-02, 7.1904e-03, -1.4913e-02, 9.2518e-03, -4.9746e-03, 1.8599e-03, -4.6972e-04, 6.1345e-05, 0.0),
    7: (-2.278, -8.7145e-03, -1.1412e-02, 1.2008e-02, -1.2988e-02, 7.1883e-03, -2.0405e-03, 2.4251e-04, 0.0, 0.0),
    8: (-2.3602, -3.7574e-02, 4.4488e-02, -1.2331e-01, 2.1009e-01, -1.7696e-01, 8.656e-02, -2.5612e-02, 4.2993e-03, -3.1782e-04),
    9: (-1.0, 4.2286e-02, 2.3715e-02, -8.5067e-02, 1.2383e-01, -8.5835e-02, 3.4504e-02, -8.4042e-03, 1.1513e-03, -6.7713e-05),
    11: (-1.0, -1.0002e-01, 6.2876e-02, -4.7844e-02, 2.8928e-02, -1.1929e-02, 3.2042e-03, -5.3057e-04, 4.8848e-05, -1.9066e-06),
    12: (-1.0, -1.4864e-01, 8.3423e-02, -4.1482e-02, 1.5043e-02, -3.7595e-03, 6.195e-04, -6.353e-05, 3.635e-06, -8.7483e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11899172B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
