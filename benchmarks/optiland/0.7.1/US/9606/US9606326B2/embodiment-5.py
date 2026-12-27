"""US9606326B2/embodiment-5: miniature camera lens, 6 elements, 3.829 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.829 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1775, None),  # 1: stop
    (2.45163, 0.45637, (1.565, 58)),
    (7.59396, 0.605272, None),
    (9.20477, 0.23, (1.65, 21.4)),
    (4.10191, 0.081038, None),  # 5
    (8.26682, 0.719611, (1.565, 58)),
    (-25.5153, 0.284103, None),
    (-4.11016, 0.741233, (1.565, 58)),
    (-1.10031, 0.057491, None),
    (-0.85234, 0.399406, (1.65, 21.4)),  # 10
    (-1.10975, 0.05, None),
    (2.19753, 0.892119, (1.583, 30.2)),
    (1.01907, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.566912, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.708971, 5.68782e-02, -2.72634e-02, 1.56637e-02, -1.0794e-02, 0.0, 0.0),
    3: (0.236639, -8.7218e-03, -1.65776e-02, 9.45562e-03, -1.2264e-02, 0.0, 0.0),
    4: (-50.0, -5.79389e-02, -1.05562e-02, -4.35616e-03, -9.04232e-03, 0.0, 0.0),
    5: (-21.082087, -4.23936e-02, 1.34494e-02, -1.28797e-02, 2.26051e-03, 0.0, 0.0),
    6: (-50.0, -4.73933e-02, 9.53978e-03, 4.18082e-03, -1.93654e-03, 0.0, 0.0),
    7: (50.0, -3.10471e-02, -4.27521e-03, -1.11608e-03, -1.32017e-03, 0.0, 0.0),
    8: (-8.505141, -3.65336e-02, -7.29941e-04, -2.04864e-03, -1.32217e-03, 0.0, 0.0),
    9: (-3.098627, -5.89622e-02, 8.52552e-04, 2.33099e-03, -5.25962e-04, -4.1855e-05, -6.1209e-05),
    10: (-3.307933, -3.67097e-02, 5.6689e-03, -2.7115e-04, -2.03627e-04, 0.0, 0.0),
    11: (-2.9653, -1.31097e-02, 8.71373e-04, -4.86806e-04, -9.68878e-05, -1.1345e-05, 1.12028e-05),
    12: (-18.96969, -2.07599e-02, 1.4551e-03, -5.43436e-04, 2.94367e-05, 1.91096e-05, -2.29183e-06),
    13: (-4.723456, -1.62875e-02, 2.12529e-03, -2.26702e-04, 2.29245e-06, 1.26375e-06, -7.06526e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606326B2/embodiment-5")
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
