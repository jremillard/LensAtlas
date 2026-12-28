"""US9110279B2/table-10: miniature camera lens, 6 elements, 4.22 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.22 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.414, 0.565, (1.514, 56.8)),  # 1
    (85.859, 0.024, None),
    (INF, 0.051, None),  # 3: stop
    (-36.468, 0.25, (1.65, 21.4)),
    (5.782, 0.5, None),  # 5
    (-17.86, 0.281, (1.634, 23.8)),
    (8.693, 0.15, None),
    (-2.636, 0.447, (1.535, 56.3)),
    (-1.84, 0.22, None),
    (500.0, 0.414, (1.607, 26.6)),  # 10
    (-3.542, 0.631, None),
    (-3.124, 0.35, (1.535, 56.3)),
    (3.578, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.323, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.5624, 2.4787e-01, -2.0887e-01, 2.3463e-01, -1.9435e-01, 7.2705e-02, -2.8006e-02),
    2: (-1.0, -1.7107e-02, 5.0825e-02, -1.7868e-01, 4.0279e-01, -5.6245e-01, 3.1869e-01),
    4: (-1.0, 8.0774e-03, 3.1548e-02, 3.1104e-01, -9.8655e-01, 1.4157e+00, -6.9992e-01),
    5: (-1.0, 1.4983e-02, 6.3713e-02, 1.1562e-01, -3.3194e-01, 4.5415e-01, -1.1422e-01),
    6: (-1.0, -2.8974e-01, -1.2566e-01, 3.388e-01, -5.9652e-01, 3.5194e-01, 0.0),
    7: (-20.0, -1.8518e-01, -5.0773e-02, 7.2881e-02, -8.454e-02, 4.9473e-02, 0.0),
    8: (3.9266, 9.3087e-02, 4.8408e-03, -2.1518e-01, 3.1606e-01, -1.763e-01, 3.9988e-02),
    9: (0.095027, -2.2955e-02, 1.6954e-02, 1.3002e-02, -4.1165e-04, 0.0, 0.0),
    10: (-10.0, -7.8189e-02, -1.118e-02, -1.0641e-02, 6.2148e-03, 0.0, 0.0),
    11: (-70.617, -1.3595e-01, 1.3529e-01, -1.3742e-01, 6.8595e-02, -1.4644e-02, 1.0742e-03),
    12: (-1.0, -4.6019e-02, -1.9341e-02, 1.2468e-02, -1.0104e-03, -1.5312e-04, 1.5039e-05),
    13: (-0.10828, -9.5383e-02, 2.1089e-02, -6.2015e-03, 1.5183e-03, -2.3995e-04, 1.5828e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9110279B2/table-10")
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
