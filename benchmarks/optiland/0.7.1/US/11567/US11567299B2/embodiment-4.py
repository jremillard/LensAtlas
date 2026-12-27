"""US11567299B2/embodiment-4: miniature camera lens, 7 elements, 6.164 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.164 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.251, None),  # 1: stop
    (7.571412355, 0.454, (2.001, 29.13)),
    (-41.27187457, 0.05, None),
    (-132.7014677, 0.2, (1.607, 26.6)),
    (5.515367638, 0.601, None),  # 5
    (622.8272113, 0.217, (1.661, 20.4)),
    (14.228786, 0.05, None),
    (13.26335107, 1.71, (1.565, 58)),
    (-5.144085663, 1.651, None),
    (-2.216068882, 0.695, (1.565, 58)),  # 10
    (-3.487743797, 0.05, None),
    (6.607556872, 1.619, (1.565, 58)),
    (-8.409463856, 0.394, None),
    (3.83757219, 1.019, (1.661, 20.4)),
    (2.253344506, 1.0, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.57, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.6278073, -2.277545e-03, 3.499184e-04, -1.496999e-04, 9.252342e-06),
    3: (1.422853, 7.714782e-03, -1.673913e-03, 1.374335e-04, -3.529139e-06),
    4: (-51.0, 1.06999e-02, -3.241157e-03, 5.235262e-04, -2.873804e-05),
    5: (-1.2416442, -5.854856e-03, -5.99018e-04, 1.160841e-04, -2.377753e-05),
    6: (49.0, -1.103981e-03, -1.460194e-03, 4.174309e-05, -5.79214e-06),
    7: (-6.501439, -5.635361e-04, -1.425749e-03, 2.739654e-04, -1.732215e-05),
    8: (17.74949, -4.83925e-03, -5.018527e-04, 1.967143e-04, -1.928177e-05),
    9: (-2.124814, -3.193301e-03, 6.42462e-05, -4.316656e-05, 5.574504e-06),
    10: (-3.981247, -9.718612e-04, -4.115455e-04, 7.135491e-05, -2.371378e-06),
    11: (-3.761212, -3.752995e-03, 3.724618e-05, -2.318903e-06, 3.585883e-07),
    12: (-27.00249, 2.223097e-03, -2.156421e-04, 6.000492e-06, -3.580586e-07),
    13: (-28.02717, 3.888841e-03, -3.851072e-04, 1.250473e-05, -2.844868e-07),
    14: (-8.505083, -4.715531e-03, -7.175988e-04, 6.002176e-05, -1.409635e-06),
    15: (-4.145962, -6.07834e-03, 2.343833e-04, -4.569162e-06, 3.170213e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11567299B2/embodiment-4")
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
