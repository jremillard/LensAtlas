"""US10012819B2/embodiment-4: miniature camera lens, 6 elements, 6.243 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.243 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (6.998692893, 0.815, (1.545, 55.96)),
    (33.09095494, 0.0, None),
    (INF, 0.566, None),
    (11.81010289, 0.375, (1.661, 20.36)),  # 5
    (7.194317535, 0.245, None),
    (-229.2627377, 0.78, (1.545, 55.96)),
    (13.86638041, 0.145, None),
    (4.160980482, 0.878, (1.545, 55.96)),
    (31.65701745, 0.999, None),  # 10
    (-4.65067255, 1.559, (1.545, 55.96)),
    (-1.618802278, 0.1, None),
    (3.359173125, 0.886, (1.661, 20.36)),
    (1.414187007, 1.533, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-8.827431, 1.917836e-03, -1.814125e-03, 1.268609e-03, -7.625681e-04, 2.377097e-04, -3.736391e-05, 1.837293e-06, 1.181645e-09),
    3: (0.0, -7.251237e-03, 1.913892e-03, -2.482011e-03, 1.303143e-03, -4.179498e-04, 7.005771e-05, -5.112509e-06, 0.0),
    5: (0.0, -1.188356e-02, -7.389139e-03, 4.912432e-03, -1.939736e-03, 4.119501e-04, -4.341071e-05, 1.185126e-06, 0.0),
    6: (-18.68556, 2.781149e-03, -8.784291e-03, 4.399581e-03, -1.344689e-03, 2.398554e-04, -2.395981e-05, 1.03043e-06, 0.0),
    7: (0.0, 7.934028e-03, -4.178535e-03, 8.270002e-04, 3.440703e-06, -5.098496e-05, 8.976389e-06, -4.484773e-07, 0.0),
    8: (0.0, -2.973559e-02, 9.985096e-03, -3.846803e-03, 9.455975e-04, -1.436693e-04, 1.174076e-05, -3.813014e-07, 0.0),
    9: (-1.02019, -3.14611e-02, 1.006988e-02, -3.19118e-03, 6.254639e-04, -7.807774e-05, 5.481098e-06, -1.573452e-07, 0.0),
    10: (0.0, -1.146293e-02, 2.884666e-03, -7.58011e-04, 9.679824e-05, -7.649257e-06, 3.493063e-07, -5.190491e-09, 0.0),
    11: (0.5927452, -1.974759e-02, 2.654042e-03, 8.990139e-06, -8.109995e-05, 1.824714e-05, -1.563114e-06, 4.698364e-08, 0.0),
    12: (-1.3332, 2.278484e-02, -1.001624e-02, 2.329012e-03, -3.605745e-04, 3.533582e-05, -1.861477e-06, 3.967154e-08, 0.0),
    13: (-19.91639, 1.158e-02, -2.708857e-03, 3.303088e-04, -2.812097e-05, 1.471937e-06, -4.171384e-08, 4.860883e-10, 0.0),
    14: (-4.400728, 1.031381e-03, -3.698278e-04, 2.252109e-05, -7.993782e-07, 1.848422e-08, -2.769042e-10, 1.978422e-12, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10012819B2/embodiment-4")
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
