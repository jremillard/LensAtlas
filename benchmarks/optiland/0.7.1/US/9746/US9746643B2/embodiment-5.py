"""US9746643B2/embodiment-5: miniature camera lens, 5 elements, 4.211 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.211 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.178, None),  # 1: stop
    (2.619856579, 0.801, (1.565, 58)),
    (22.44031075, 0.359, None),
    (9.289883667, 0.619, (1.565, 58)),
    (-5.860242904, 0.257, None),  # 5
    (-1.103740879, 0.574, (1.65, 21.4)),
    (-1.628526736, 0.05, None),
    (5.706526229, 0.833, (1.583, 30.2)),
    (-3.054497013, 0.388, None),
    (-2.182932859, 0.419, (1.583, 30.2)),  # 10
    (6.142379884, 0.5, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.654, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-10.18743, 5.087558e-02, -3.931867e-02, 4.261705e-03, 4.853782e-03, -7.117559e-03, 1.446733e-03),
    3: (-36.60821, -5.167502e-02, -3.503191e-02, 2.663119e-02, -2.493933e-02, 1.29304e-02, -2.273871e-03),
    4: (22.05838, -7.536045e-02, -1.416246e-02, -4.037038e-02, 8.767563e-03, 2.982246e-02, -1.346964e-02),
    5: (-6.85204, -3.669699e-02, -5.917379e-02, 9.965343e-03, 6.688493e-03, -3.52837e-04, -1.205367e-03),
    6: (-3.016346, -1.265325e-02, 1.232353e-02, 6.998031e-03, -3.850589e-03, -7.964218e-03, 3.547856e-03),
    7: (-1.169209, 5.890609e-02, 8.244388e-03, 8.911492e-03, -4.811233e-03, -2.512882e-03, 1.157395e-03),
    8: (-31.35558, -6.61236e-02, 3.355475e-02, -7.261958e-03, -5.951389e-03, 3.438691e-03, -6.483059e-04),
    9: (-0.4270897, -2.404983e-02, 1.687846e-02, -4.425273e-03, -1.356273e-04, -3.667174e-04, 1.281835e-04),
    10: (0.1824131, 1.123612e-02, -6.275812e-04, -3.430921e-04, -5.180538e-04, -1.881813e-04, 1.077484e-04),
    11: (-23.99117, -1.706769e-02, -1.865036e-05, -1.193521e-05, 4.721293e-06, 4.095122e-07, -2.171827e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746643B2/embodiment-5")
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
