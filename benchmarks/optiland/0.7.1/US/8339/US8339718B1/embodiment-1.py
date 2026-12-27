"""US8339718B1/embodiment-1: miniature camera lens, 5 elements, 4.03 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.03 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.51305, 0.553, (1.544, 55.9)),  # 1
    (-28.2609, -0.013, None),
    (INF, 0.12, None),  # 3: stop
    (-3.7185, 0.23, (1.64, 23.3)),
    (-18.5737, 0.516, None),  # 5
    (-5.0817, 0.354, (1.64, 23.3)),
    (-21.9292, 0.253, None),
    (-3.1071, 0.84, (1.544, 55.9)),
    (-0.87545, 0.333, None),
    (-3.2082, 0.361, (1.535, 56.3)),  # 10
    (1.47852, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.368, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.97732, 2.0696e-01, -2.0139e-01, 1.9364e-01, -1.84489e-01, 1.09643e-01, -1.04043e-01),
    2: (-90.0, -6.90303e-02, 3.43866e-02, 6.39919e-03, -1.28341e-01, -1.66863e-01, 3.3487e-01),
    4: (4.14464, 2.60325e-02, 1.06813e-01, 1.35118e-01, -1.01126e+00, 1.1056e+00, 7.67375e-03),
    5: (-74.5171, 2.41762e-02, 4.10416e-02, 4.47288e-02, -7.92295e-01, 1.41357e+00, -1.2012e+00),
    6: (37.6164, -2.67235e-01, -9.056e-02, 2.03684e-01, -4.48644e-01, 2.27678e-01, 0.0),
    7: (52.081, -2.1485e-01, 1.87812e-02, 4.27433e-02, -4.13178e-02, 3.54939e-02, 0.0),
    8: (1.30635, -5.67398e-02, 1.28426e-01, -2.15965e-01, 2.40336e-01, -1.31608e-01, 2.69116e-02),
    9: (-3.02797, -1.01686e-01, 1.19412e-01, -1.01397e-01, 5.67904e-02, -1.64566e-02, 1.60252e-03),
    10: (-33.6326, -3.62189e-03, -2.80657e-02, 9.46298e-03, -6.27482e-04, -1.19854e-04, 1.69389e-05),
    11: (-9.81397, -4.99312e-02, 1.38888e-02, -5.18502e-03, 1.25034e-03, -1.74699e-04, 1.08934e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8339718B1/embodiment-1")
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
