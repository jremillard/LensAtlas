"""US9823442B2/embodiment-5: miniature camera lens, 5 elements, 4.209 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.209 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.433, None),  # 1: stop
    (2.432829617, 0.556, (1.565, 58)),
    (68.36567361, 0.049, None),
    (3.318817045, 0.2, (1.65, 21.4)),
    (2.16201341, 0.673, None),  # 5
    (5.921467302, 0.2, (1.65, 21.4)),
    (6.422508767, 0.122, None),
    (-4.153318524, 2.125, (1.565, 58)),
    (-1.159241715, 0.197, None),
    (1.946246782, 0.43, (1.583, 30.2)),  # 10
    (0.817216494, 0.8, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.851, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-8.002215, 7.833233e-02, -2.971191e-02, 1.247258e-02, 1.932933e-03, -3.058413e-03, 8.065187e-04),
    3: (50.0, 3.116555e-02, -1.169939e-02, 1.603163e-02, -1.110678e-02, 2.768042e-03, 4.09287e-05),
    4: (-18.36652, 4.563579e-03, 2.256691e-02, -1.665279e-02, 1.359992e-02, -1.10968e-02, 3.476141e-03),
    5: (-9.812081, 2.055864e-02, -1.175321e-02, 1.332514e-02, -6.080281e-03, -4.31508e-03, 2.059318e-03),
    6: (19.02807, -1.153176e-01, -7.534386e-02, 1.907088e-02, -2.974293e-02, 1.883453e-02, -3.103491e-03),
    7: (7.193842, -5.076804e-02, -5.650142e-02, 1.288231e-02, 9.385409e-03, -2.676258e-03, 2.236405e-04),
    8: (-20.24824, -1.753434e-03, 1.42517e-02, -1.21268e-03, -3.883822e-03, 1.6228e-03, -2.033503e-04),
    9: (-3.00466, -3.592889e-02, 2.340127e-03, -1.879437e-05, 1.211638e-04, -3.696897e-05, 1.192365e-06),
    10: (-20.00386, -3.710022e-02, 3.489342e-03, 7.548091e-05, -5.625576e-05, -3.737801e-06, 3.848981e-07),
    11: (-4.347791, -3.438837e-02, 5.475362e-03, -4.513575e-04, -3.051596e-05, 6.661925e-06, -3.083795e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823442B2/embodiment-5")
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
