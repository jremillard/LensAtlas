"""US9366845B2/embodiment-4: miniature camera lens, 7 elements, 3.66 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.321, None),  # 1: stop
    (1.454, 0.5, (1.544, 55.9)),
    (8.355, 0.079, None),
    (2.92, 0.166, (1.65, 21.4)),
    (1.814, 0.254, None),  # 5
    (8.485, 0.32, (1.544, 55.9)),
    (41.177, 0.152, None),
    (-8.9, 0.23, (1.65, 21.4)),
    (-37.88, 0.069, None),
    (3.72, 0.28, (1.65, 21.4)),  # 10
    (2.923, 0.246, None),
    (2.284, 0.49, (1.544, 55.9)),
    (4.372, 0.291, None),
    (2.176, 0.53, (1.535, 55.7)),
    (1.324, 0.4, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.138, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.19505, -2.2156e-03, -1.2443e-02, 3.6453e-02, -6.6713e-02, 5.3092e-02, -1.6996e-02, 0.0),
    3: (20.741, -1.2598e-01, 3.4058e-01, -4.8528e-01, 3.9206e-01, -1.7039e-01, 3.4459e-02, 0.0),
    4: (-46.124, -1.3019e-01, 4.2228e-01, -5.2414e-01, 3.7918e-01, -1.4705e-01, 3.3003e-02, 0.0),
    5: (-21.269, 1.3082e-01, -1.8193e-01, 5.0362e-01, -5.8488e-01, 3.2088e-01, -3.0998e-02, 0.0),
    6: (5.2858, -6.8701e-02, -1.5778e-02, 1.4729e-02, -2.1419e-02, 6.4515e-02, -5.9778e-02, 0.0),
    7: (85.464, -4.4126e-02, -4.8248e-02, 9.5743e-03, -5.0046e-02, 1.0606e-02, 1.0691e-11, 0.0),
    8: (78.986, -3.3229e-02, 1.1723e-02, -6.1279e-02, 5.0433e-03, 1.0062e-02, 6.6539e-12, 0.0),
    9: (90.0, -1.2754e-01, 1.2914e-01, -1.0206e-01, -1.1796e-01, 3.0849e-01, -2.0052e-01, 4.5152e-02),
    10: (-74.189, -1.5997e-01, 2.5331e-01, -4.3556e-01, 3.9694e-01, -1.6929e-01, 2.4321e-02, -2.9257e-10),
    11: (-34.802, -1.8448e-01, 2.4939e-01, -3.0052e-01, 2.1924e-01, -8.0748e-02, 1.1196e-02, 6.2381e-05),
    12: (-13.809, -6.0019e-02, 3.6832e-02, -8.2611e-02, 5.095e-02, -1.8032e-02, 3.0605e-03, 0.0),
    13: (-90.0, -2.2468e-02, 9.7575e-03, -2.55e-02, 1.1145e-02, -1.7265e-03, 8.3296e-05, 0.0),
    14: (-1.7163, -3.8527e-01, 1.9159e-01, -5.8391e-02, 1.3522e-02, -2.2749e-03, 2.3095e-04, -1.019e-05),
    15: (-2.0663, -2.6819e-01, 1.6462e-01, -7.5541e-02, 2.2794e-02, -4.1793e-03, 4.1443e-04, -1.6902e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366845B2/embodiment-4")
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
