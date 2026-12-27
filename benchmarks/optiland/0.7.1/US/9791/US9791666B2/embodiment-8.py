"""US9791666B2/embodiment-8: miniature camera lens, 4 elements, 4.01 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.01 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.864, 0.982, (1.544, 55.9)),  # 1
    (-2.967, -0.125, None),
    (INF, 0.175, None),  # 3: stop
    (-3.647, 1.826, (1.633, 23.4)),
    (-8.761, 0.543, None),  # 5
    (-2.871, 0.3, (1.633, 23.4)),
    (-5.828, 0.067, None),
    (-2.004, 0.367, (1.544, 55.9)),
    (-30.83, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.119, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.1033, 1.1725e-01, -1.0789e-01, 6.748e-02, -3.5887e-02, 0.0, 0.0),
    2: (-1.0069, 6.9593e-03, -3.2234e-02, 2.5629e-03, 0.0, 0.0, 0.0),
    4: (4.9233, 4.9699e-02, -7.272e-02, 2.7729e-01, -5.5807e-01, 5.7763e-01, -2.2973e-01),
    5: (-50.0, -1.3199e-03, 8.2085e-02, -2.3948e-01, 6.7925e-01, -9.0777e-01, 4.9519e-01),
    6: (-1.0, -3.8041e-01, 3.1694e-01, -5.4836e-01, 9.1649e-01, -6.0326e-01, 0.0),
    7: (26.275, 3.5008e-01, -1.9242e-01, -1.5468e+00, 3.1529e+00, -2.2155e+00, 5.2263e-01),
    8: (-7.9943, 8.9369e-01, -1.4357e+00, 5.1213e-01, 5.3023e-01, -3.5063e-01, -5.0573e-05),
    9: (-1.0, 2.2598e-01, -5.2207e-01, 6.1235e-01, -5.2575e-01, 2.6978e-01, -5.8535e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9791666B2/embodiment-8")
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
