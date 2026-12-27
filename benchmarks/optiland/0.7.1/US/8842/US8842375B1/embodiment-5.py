"""US8842375B1/embodiment-5: miniature camera lens, 5 elements, 3.96 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.279, None),  # 1: stop
    (1.63, 0.444, (1.565, 57.7)),
    (3.629, 0.37, None),
    (3.2, 0.269, (1.64, 23.3)),
    (2.054, 0.223, None),  # 5
    (110.107, 0.579, (1.565, 57.7)),
    (-2.078, 0.276, None),
    (-0.954, 0.377, (1.64, 23.3)),
    (-1.411, 0.142, None),
    (1.785, 0.897, (1.535, 55.7)),  # 10
    (1.571, 0.649, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.678, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.3404, 1.0466e-01, -2.3653e-03, 6.6135e-03, -1.0664e-02, 3.148e-02, -1.9778e-02, 0.0),
    3: (-0.95786, -1.1077e-02, -1.9563e-02, 8.0021e-02, -1.5129e-01, 1.3056e-01, -6.2895e-02, 0.0),
    4: (-30.0, -8.7269e-02, -1.0911e-01, -2.8631e-02, 1.1174e-01, -1.1422e-01, 2.3309e-02, 0.0),
    5: (2.1406, -1.8386e-01, 6.843e-02, -1.9094e-01, 2.6403e-01, -1.9753e-01, 5.2537e-02, 0.0),
    6: (-1.0, -1.1964e-02, 8.1812e-03, 7.1734e-02, -6.0382e-02, 1.6754e-02, -2.9914e-03, 0.0),
    7: (-7.0649, -8.6115e-02, -9.8008e-02, 2.4703e-01, -1.1318e-01, 1.3743e-02, -2.4281e-05, 0.0),
    8: (-3.7137, -6.3228e-03, -4.2004e-01, 8.771e-01, -6.6232e-01, 2.3112e-01, -3.1726e-02, 0.0),
    9: (-7.8711, -2.7839e-01, 2.1403e-01, -8.3059e-02, 4.2521e-02, -1.5163e-02, 1.9284e-03, 0.0),
    10: (-3.7328, -3.1807e-01, 1.8652e-01, -8.6756e-02, 2.6113e-02, -3.8199e-03, 1.7742e-04, 4.8208e-06),
    11: (-0.63054, -2.1034e-01, 7.7739e-02, -2.4875e-02, 5.2344e-03, -7.0816e-04, 5.5881e-05, -2.1019e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8842375B1/embodiment-5")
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
