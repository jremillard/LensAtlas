"""US8405919B2/embodiment-5: miniature camera lens, 4 elements, 2.94 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.94 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.81488, 0.374, (1.514, 56.8)),  # 1
    (9.8226, 0.054, None),
    (INF, 0.354, None),  # 3: stop
    (2.30647, 0.252, (1.535, 56.3)),
    (2.11146, 0.506, None),  # 5
    (-5.1056, 0.656, (1.535, 56.3)),
    (-0.64169, 0.05, None),
    (-29.2312, 0.405, (1.544, 55.9)),
    (0.69294, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.208, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.84691, -3.0187e-02, -7.70714e-02, -1.11744e-02, -1.11484e-01, 1.68791e-02, 0.0),
    2: (-30.0, -1.41764e-01, -4.73188e-02, -1.27282e-01, 2.97856e-01, -2.9832e-01, 0.0),
    4: (4.3399, -2.8467e-01, -6.98347e-02, -1.94799e-01, 2.96525e-01, 2.1962e-01, -9.69574e-02),
    5: (3.41989, -1.9593e-01, -1.59772e-01, -5.71142e-03, 9.26092e-02, -1.36296e-01, 1.78981e-01),
    6: (0.343575, -3.33699e-02, -2.42609e-02, 1.62702e-01, -2.31357e-01, 5.65353e-02, -6.27849e-03),
    7: (-3.82558, -2.11042e-01, 1.12918e-01, 8.68169e-02, -6.13312e-02, 1.73963e-02, -7.35468e-03),
    8: (-30.0, -2.13249e-01, 1.06353e-01, -7.30569e-03, -2.99691e-03, 7.37853e-04, -4.46646e-04),
    9: (-6.5502, -1.46807e-01, 7.7289e-02, -3.20617e-02, 6.59975e-03, -3.12992e-04, -5.44347e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8405919B2/embodiment-5")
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
