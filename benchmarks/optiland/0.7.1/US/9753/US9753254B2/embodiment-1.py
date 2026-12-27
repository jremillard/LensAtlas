"""US9753254B2/embodiment-1: miniature camera lens, 4 elements, 7.31 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.31 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.983, 1.16, (1.544, 55.9)),  # 1
    (-8.856, 0.142, None),
    (INF, 0.301, None),  # 3: stop
    (-2.041, 0.25, (1.639, 23.5)),
    (-44.883, 1.954, None),  # 5
    (12.682, 0.718, (1.639, 23.5)),
    (-4.948, 0.149, None),
    (-18.211, 0.268, (1.544, 55.9)),
    (3.241, 0.4, None),
    (INF, 0.5, (1.517, 64.2)),  # 10
    (INF, 1.155, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.5824, 2.3141e-02, 6.106e-04, 9.114e-04, -4.2555e-04, 1.2551e-04, 0.0),
    2: (30.202, 2.0975e-02, 5.1272e-03, -6.5661e-03, 3.5066e-03, -5.4245e-04, 0.0),
    4: (0.03599, 3.4051e-01, -3.4149e-01, 2.8462e-01, -1.5e-01, 3.6297e-02, 0.0),
    5: (90.0, 3.1787e-01, -2.723e-01, 2.0605e-01, -8.4993e-02, 8.2219e-03, 7.2199e-03),
    6: (52.196, 7.3545e-03, -2.4244e-02, 1.0277e-02, -6.8006e-03, 1.0792e-03, 7.0772e-05),
    7: (-80.734, -1.9451e-02, -5.9541e-03, -5.4648e-03, 2.9856e-03, -6.253e-04, 5.1479e-05),
    8: (90.0, -1.0289e-01, 3.5013e-02, 3.9644e-03, -2.6975e-03, 2.7538e-04, 6.5242e-06),
    9: (-31.724, -6.7294e-02, 3.2905e-02, -8.9993e-04, -1.7794e-03, 2.6735e-04, 1.1511e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753254B2/embodiment-1")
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
