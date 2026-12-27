"""US9091801B2/embodiment-3: miniature camera lens, 5 elements, 3.88 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.88 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.741, 0.557, (1.544, 55.9)),
    (-61.335, 0.116, None),
    (-2.466, 0.31, (1.634, 23.8)),
    (-2.104, 0.1, None),  # 5
    (-18.868, 0.265, (1.65, 21.4)),
    (4.353, 0.445, None),
    (2.474, 0.48, (1.53, 55.8)),
    (2.772, 0.597, None),
    (2.195, 0.7, (1.535, 55.7)),  # 10
    (1.43, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.4453, 2.6148e-03, 6.7454e-02, -4.0649e-01, 5.9576e-01, -4.2755e-01, -2.9605e-02),
    3: (-1.0, -1.9374e-01, -1.5519e-01, 8.6949e-01, -1.8553e+00, 1.4329e+00, -2.668e-01),
    4: (5.6177, -6.8543e-02, 2.721e-01, 2.8104e-01, -1.4269e+00, 1.2075e+00, 0.0),
    5: (0.75879, 1.6607e-01, 1.2012e-01, -5.2587e-01, 2.3286e-01, 6.2874e-02, 0.0),
    6: (-15.0, 1.1211e-01, -1.1545e-01, -2.7913e-01, 2.7945e-01, -2.1689e-02, 0.0),
    7: (-15.0, -2.8887e-02, 9.1293e-02, -1.2598e-01, -1.4926e-02, 2.1114e-01, -1.0165e-01),
    8: (-1.0, -1.2097e-01, 8.8751e-02, -7.939e-02, 4.132e-02, -1.9357e-02, 4.2234e-03),
    9: (1.0705, -1.6065e-01, 1.1457e-01, -5.6335e-02, 9.9183e-03, 7.9241e-04, -3.8292e-04),
    10: (-0.44645, -2.4291e-01, 2.866e-02, 1.3594e-02, -3.1274e-03, -4.9431e-05, 2.3963e-05),
    11: (-0.83162, -2.1549e-01, 7.1212e-02, -1.9868e-02, 3.497e-03, -3.5292e-04, 1.5457e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9091801B2/embodiment-3")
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
