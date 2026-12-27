"""US9989741B1/embodiment-7: miniature camera lens, 5 elements, 9.04 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.04 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.205, None),  # 1: stop
    (5.396, 2.156, (1.544, 55.9)),
    (-5.024, 0.05, None),
    (-4.336, 1.063, (1.639, 23.5)),
    (-11.775, 0.092, None),  # 5
    (-100.909, 0.48, (1.544, 55.9)),
    (5.333, 0.346, None),
    (2.241, 1.745, (1.544, 55.9)),
    (3.297, 0.427, None),
    (INF, 0.643, None),  # 10
    (5.726, 0.423, (1.544, 55.9)),
    (3.352, 1.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.578, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.2419, -1.7224e-03, -4.8706e-04, -4.1739e-04, 1.437e-04, -4.1975e-05, 5.3969e-06, -2.9207e-07),
    2: (-2.9099, -3.0554e-03, -4.2463e-04, -3.6597e-04, 1.5156e-04, -3.9411e-05, 3.9072e-06, 2.6251e-08),
    3: (1.3026, 1.6496e-02, -1.5129e-02, 2.9776e-03, 1.3047e-03, -7.5869e-04, 1.5211e-04, -1.2644e-05),
    4: (1.4614, 3.405e-02, -1.6629e-02, 4.3047e-03, 4.2647e-04, -4.8873e-04, 1.2506e-04, -1.3724e-05),
    5: (37.857, 2.936e-02, -2.5092e-02, 1.8237e-02, -7.6634e-03, 1.7168e-03, -1.2983e-04, -4.7854e-06),
    6: (90.0, 8.2452e-03, -2.2605e-02, 1.8204e-02, -7.5469e-03, 1.4974e-03, -6.5026e-05, -1.1849e-05),
    7: (-41.954, -3.621e-02, 8.108e-03, -2.1425e-03, 2.3297e-04, 3.9693e-05, -2.9516e-05, 4.5258e-06),
    8: (-4.8874, -1.0022e-02, 3.2443e-03, -3.8127e-03, 1.5914e-03, -4.0697e-04, 4.6896e-05, -9.9257e-07),
    9: (-1.8462, -8.065e-04, 2.5536e-03, -1.5319e-03, 3.9918e-04, 1.1428e-05, -1.3588e-05, 4.7375e-06),
    11: (-37.163, -7.1222e-02, 1.0323e-02, 1.7354e-04, -5.6026e-04, 9.9623e-05, 6.6221e-06, 9.8223e-07),
    12: (-11.031, -6.2934e-02, 1.4752e-02, -2.5764e-03, 4.8647e-05, 9.7943e-05, -2.1967e-05, 1.8051e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989741B1/embodiment-7")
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
