"""US9195030B2/embodiment-3: miniature camera lens, 6 elements, 4.21 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.21 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.321, None),  # 1: stop
    (1.521, 0.361, (1.544, 55.9)),
    (1.81, 0.226, None),
    (1.817, 0.355, (1.544, 55.9)),
    (3.674, 0.155, None),  # 5
    (457.919, 0.352, (1.544, 55.9)),
    (-2.673, 0.123, None),
    (-1.347, 0.844, (1.64, 23.3)),
    (-3.939, 0.117, None),
    (2.001, 0.5, (1.544, 55.9)),  # 10
    (5.733, 0.834, None),
    (13.982, 0.38, (1.544, 55.9)),
    (2.035, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.295, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.54726, -2.4761e-02, -7.3143e-02, 3.395e-01, -7.1651e-01, 7.2937e-01, -3.0317e-01, 0.0),
    3: (1.3077, -1.1839e-01, -2.0234e-03, 1.1113e-01, -3.2925e-01, 3.3859e-01, -2.0969e-01, 0.0),
    4: (-6.1311, -3.0212e-02, 8.6577e-03, -5.8136e-01, 1.3202e+00, -1.6418e+00, 7.2561e-01, 0.0),
    5: (-17.438, -8.5933e-02, -1.8836e-01, 4.5294e-02, -1.4841e-01, 2.2212e-01, -4.8987e-03, 0.0),
    6: (-2.1551, -1.3194e-01, -4.474e-02, -2.8077e-01, 2.3831e-01, 3.5278e-01, -2.791e-01, 0.0),
    7: (-8.2908, -8.0639e-02, -1.105e-01, 1.6801e-01, -2.6626e-02, -6.2682e-02, 3.6509e-02, 0.0),
    8: (-0.94518, 1.1101e-01, -2.1823e-01, 5.8895e-01, -8.0051e-01, 5.4346e-01, -1.4081e-01, 2.2916e-05),
    9: (-0.48701, -8.8554e-02, 1.705e-01, -1.332e-01, 7.5254e-02, -2.3208e-02, 2.7275e-03, 6.8951e-06),
    10: (-14.579, 4.1595e-02, -6.0384e-02, 3.9784e-02, -1.5741e-02, 3.6146e-03, -4.4886e-04, 0.0),
    11: (-2.8676, 4.6531e-02, -6.0074e-02, 3.3119e-02, -1.0411e-02, 1.8754e-03, -1.789e-04, 0.0),
    12: (24.836, -1.7891e-01, 1.0689e-01, -4.8477e-02, 1.4423e-02, -2.4341e-03, 2.1147e-04, -7.3929e-06),
    13: (-9.7908, -9.2937e-02, 4.6012e-02, -1.7379e-02, 4.2118e-03, -6.2793e-04, 5.1901e-05, -1.789e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9195030B2/embodiment-3")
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
