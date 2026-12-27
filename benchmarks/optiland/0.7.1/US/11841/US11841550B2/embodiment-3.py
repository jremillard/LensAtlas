"""US11841550B2/embodiment-3: miniature camera lens, 6 elements, 3.96 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.175, None),  # 1: stop
    (-1.871, 0.359, (1.669, 19.5)),
    (-2.254, 0.033, None),
    (-21.112, 0.808, (1.544, 56)),
    (-2.182, 0.093, None),  # 5
    (INF, 3.0, (1.517, 64.2)),
    (INF, 0.093, None),
    (-11.106, 0.229, (1.679, 18.4)),
    (5.823, 0.251, None),
    (33.423, 1.099, (1.544, 56)),  # 10
    (-2.406, 0.035, None),
    (INF, 0.0, None),
    (7.003, 0.572, (1.529, 45.4)),
    (6.406, 0.049, None),
    (1.122, 0.415, (1.544, 56)),  # 15
    (0.898, 0.75, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.193, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.8625, 5.2662e-02, -3.5147e-01, 1.239e+00, -2.318e+00, 2.2471e+00, -8.7675e-01, 0.0),
    3: (-2.9236, 1.1749e-02, -1.7501e-02, -7.1655e-02, 4.2201e-01, -5.6964e-01, 2.5473e-01, 0.0),
    4: (-15.219, -4.3865e-02, -1.017e-01, 1.8958e-01, -9.5213e-02, -7.9106e-02, 6.3192e-02, 0.0),
    5: (1.5673, -1.3186e-02, 2.339e-02, -4.4292e-02, 4.9984e-02, -2.8195e-02, 6.1319e-03, 0.0),
    8: (-48.609, -1.2248e-02, 3.5292e-02, -1.5759e-02, 3.4061e-03, -3.3242e-04, 7.963e-06, 0.0),
    9: (2.5244, -5.4202e-03, 8.1373e-04, 1.1452e-02, -6.7095e-03, 1.5381e-03, -1.3337e-04, 0.0),
    10: (-1.0, 5.5139e-02, -7.518e-02, 5.0484e-02, -1.6518e-02, 2.7576e-03, -1.8917e-04, 0.0),
    11: (-1.2647, 3.2134e-02, -3.0073e-02, 1.4294e-02, -2.8103e-03, 2.1815e-04, 3.0817e-06, 0.0),
    13: (-0.00057981, 2.7267e-02, -1.5135e-02, 1.2549e-02, -5.9933e-03, 1.2665e-03, -1.0001e-04, 0.0),
    14: (-14.833, -2.2195e-02, 4.7035e-02, -2.424e-02, 5.9197e-03, -8.2902e-04, 5.2622e-05, 0.0),
    15: (-3.1852, 4.6513e-02, -1.0862e-01, 3.4908e-02, 3.6228e-03, -4.2085e-03, 8.2082e-04, -5.1276e-05),
    16: (-1.97, 4.1464e-02, -1.413e-01, 8.8351e-02, -2.9061e-02, 5.6303e-03, -6.1558e-04, 2.9378e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11841550B2/embodiment-3")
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
