"""US11487088B2/embodiment-2: wide-angle lens, 7 elements, 5.07 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.07 / 1.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.8536, 0.437, (1.545, 56.1)),  # 1
    (4.7664, 0.119, None),
    (INF, 0.154, None),  # 3: stop
    (-86.9565, 0.736, (1.545, 56.1)),
    (-3.8586, -0.133, None),  # 5
    (INF, 0.163, None),
    (7.1123, 0.384, (1.701, 14.8)),
    (3.8177, 0.593, None),
    (4.4329, 0.28, (1.584, 28.2)),
    (4.9138, 0.382, None),  # 10
    (-6.5876, 0.411, (1.566, 37.4)),
    (9.4496, 0.116, None),
    (3.9584, 1.2, (1.544, 56)),
    (-1.7205, 0.247, None),
    (15.9414, 0.665, (1.534, 55.9)),  # 15
    (1.2753, 1.0, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.327, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.129332, -1.1018267e-02, -2.87926676e-03, -3.33635612e-03, 2.58233261e-03, -2.17692489e-03, 6.04188401e-04, 0.0, 0.0, 0.0),
    2: (7.26392, -3.18838443e-02, 1.43483437e-03, -1.87152919e-02, 1.42906166e-02, -6.5320979e-03, 1.55787622e-03, 0.0, 0.0, 0.0),
    4: (95.0, -2.6632663e-02, -1.12719039e-03, -2.34649966e-03, 9.43779941e-04, 8.83410602e-04, -2.134256e-04, 0.0, 0.0, 0.0),
    5: (0.0, 1.78808843e-02, -4.35943003e-02, 4.41728741e-02, -3.53944287e-02, 1.93795904e-02, -6.21617563e-03, 8.13299133e-04, 0.0, 0.0),
    7: (0.0, -2.98994815e-03, -3.41954696e-03, -1.31517711e-02, 1.80229195e-02, -1.32285366e-02, 4.80144469e-03, -7.26637191e-04, 0.0, 0.0),
    8: (0.0, -3.37061213e-02, 2.6309148e-02, -2.67623967e-02, 1.63249028e-02, -6.78295168e-03, 1.61315625e-03, -1.71114911e-04, 0.0, 0.0),
    9: (-67.1906, 3.21202746e-02, -5.61701423e-02, 7.77949103e-03, 3.29654504e-02, -3.73803355e-02, 1.8387423e-02, -4.41761188e-03, 4.17409096e-04, 0.0),
    10: (0.0, -2.79283859e-02, 3.22168978e-02, -8.27770226e-02, 9.29545442e-02, -6.01854731e-02, 2.34839872e-02, -5.45259612e-03, 6.86774987e-04, -3.5480812e-05),
    11: (0.0, 2.02022499e-02, -2.00836265e-02, -6.9938197e-03, 1.62854237e-02, -7.38524387e-03, 9.83901912e-04, 1.60718327e-04, -5.61681129e-05, 4.19567988e-06),
    12: (0.0, 1.92606759e-04, -5.43990041e-02, 2.02949321e-02, -1.52209733e-03, -1.03557083e-03, 3.865656e-04, -5.46785155e-05, 2.82731128e-06, 0.0),
    13: (0.0, 1.74560212e-02, -2.34340662e-02, 9.11969677e-03, -2.08892954e-03, 2.24003423e-04, -4.98476567e-06, -7.78939916e-07, 4.14350829e-08, 0.0),
    14: (-6.81768, -1.03466621e-02, 3.09657382e-02, -1.12946896e-02, 1.83227654e-03, -1.40745957e-04, 2.15739103e-06, 4.30349429e-07, -2.950459e-08, 5.97549169e-10),
    15: (0.0, -4.78013183e-02, 2.49491516e-04, 2.93472764e-03, -6.62506328e-04, 7.09898075e-05, -4.19720396e-06, 1.32159101e-07, -1.7395361e-09, 0.0),
    16: (-4.41405, -3.52819811e-02, 8.68993559e-03, -1.4983518e-03, 1.71754223e-04, -1.27238841e-05, 5.87068524e-07, -1.58277752e-08, 2.17996429e-10, -1.06305929e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11487088B2/embodiment-2")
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
