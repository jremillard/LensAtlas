"""US10520704B2/embodiment-9: miniature camera lens, 6 elements, 6.04 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 6.04 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.0, 1.2, (1.545, 56)),  # 1
    (3.043, 1.962, None),
    (-2.474, 0.8, (1.639, 23.5)),
    (-3.409, 0.1, None),
    (10.712, 2.411, (1.544, 55.9)),  # 5
    (-35.213, -0.143, None),
    (INF, 1.054, None),  # 7: stop
    (6.094, 3.654, (1.534, 55.9)),
    (-9.957, 0.1, None),
    (9.196, 2.666, (1.534, 55.9)),  # 10
    (-3.988, 0.207, None),
    (-2.436, 1.127, (1.639, 23.5)),
    (-12.932, 2.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.868, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-8.5869, -2.3319e-03, -1.4867e-04, 2.6688e-05, -3.9745e-07),
    2: (-0.64134, -3.3315e-03, -2.4685e-04, -1.886e-05, 3.5289e-06),
    3: (-3.261, -1.1135e-03, -3.9643e-04, -1.0015e-04, 3.6339e-06),
    4: (-3.5607, 4.3997e-03, -4.115e-04, 3.4911e-05, -7.531e-07),
    5: (9.9803, -3.5082e-03, 5.5148e-04, -1.7246e-05, -6.3415e-07),
    6: (15.706, -6.2278e-03, 5.6181e-04, -3.4334e-05, 3.132e-06),
    8: (-1.103, -1.274e-03, -7.7428e-05, 1.573e-05, -2.9141e-07),
    9: (-13.885, -3.8612e-03, 4.0325e-04, -1.2938e-05, 4.1059e-07),
    10: (-15.131, -2.4867e-03, 5.6567e-05, 4.699e-05, -4.0147e-06),
    11: (-8.8143, -1.0797e-02, 1.1472e-03, -5.7469e-05, 8.1261e-07),
    12: (-4.2539, -1.1083e-03, -1.9023e-04, 4.3262e-05, -9.8505e-07),
    13: (-99.0, 1.1093e-02, -1.4429e-03, 1.2349e-04, -2.8472e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520704B2/embodiment-9")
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
