"""US9952410B2/embodiment-8: miniature camera lens, 6 elements, 1.15 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.15 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.479, 1.459, (1.535, 55.8)),  # 1
    (1.889, 2.383, None),
    (-1.683, 1.03, (1.544, 56)),
    (-2.312, 0.613, None),
    (INF, 0.143, None),  # 5: stop
    (2.363, 0.629, (1.535, 55.8)),
    (-1.434, 0.223, None),
    (-2.023, 0.819, (1.535, 55.8)),
    (-0.689, 0.171, None),
    (-0.531, 0.3, (1.65, 21.5)),  # 10
    (-2.701, 0.092, None),
    (-2.874, 1.105, (1.544, 55.9)),
    (-0.677, 0.038, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.633, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.9978, 1.7782e-03, -3.4955e-04, 1.8571e-05, -3.2944e-07, 0.0, 0.0),
    2: (-0.21125, -3.0299e-02, 1.3876e-02, -4.1247e-03, 4.4219e-04, 0.0, 0.0),
    3: (-0.99027, 6.265e-02, -1.2813e-02, 1.4674e-03, 2.3509e-04, 0.0, 0.0),
    4: (-1.9875, 1.0171e-01, -4.4401e-02, 2.8656e-02, 6.3671e-03, 0.0, 0.0),
    6: (-19.902, 2.513e-01, -5.57e-01, 1.4669e+00, -3.7204e+00, 3.1105e+00, 0.0),
    7: (-4.4815, 6.5987e-02, -6.8587e-01, 1.4733e+00, -2.8585e+00, 1.7176e+00, 0.0),
    8: (-5.5971, 1.6919e-01, -5.8775e-01, 7.4011e-02, -1.7289e-01, 0.0, 0.0),
    9: (-1.6813, 4.3388e-01, -5.579e-01, -2.4696e-01, 8.5868e-01, -4.9276e-01, 0.0),
    10: (-1.1812, 5.0906e-01, -5.5101e-01, 5.3649e-01, -2.9338e-01, 0.0, 0.0),
    11: (-0.70588, -1.8408e-01, 5.3474e-01, -3.2268e-01, 4.2221e-02, 1.1245e-02, 0.0),
    12: (1.1425, 1.417e-01, 1.1366e-01, -1.2043e-01, 4.4793e-02, -5.6224e-03, -1.9545e-04),
    13: (-1.86, 1.7836e-01, 4.395e-02, -1.6082e-01, 1.2146e-01, -3.6309e-02, 3.6504e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952410B2/embodiment-8")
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
