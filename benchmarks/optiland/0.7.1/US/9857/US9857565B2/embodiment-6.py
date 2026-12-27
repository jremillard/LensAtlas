"""US9857565B2/embodiment-6: camera lens, 7 elements, 3.743 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.743 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.90606989, 1.166, (1.723, 37.99)),  # 1
    (5.973933923, 4.39, None),
    (-15.8193348, 1.324, (1.487, 70.44)),
    (5.709377272, 2.193, None),
    (11.27962849, 9.104, (1.806, 33.27)),  # 5
    (-9.735919902, -0.436, None),
    (INF, 0.486, None),  # 7: stop
    (9.475255149, 4.617, (1.565, 58)),
    (-5.590309202, 0.05, None),
    (-9.993664538, 0.652, (2.003, 19.32)),  # 10
    (8.995075177, 1.722, None),
    (26.0920536, 2.825, (1.497, 81.61)),
    (-9.253197006, 0.283, None),
    (9.369000324, 3.151, (1.954, 32.32)),
    (14.15308998, 1.2, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.978, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-23.56112, 2.712847e-03, -3.634951e-04, 2.57621e-05, -1.194274e-06),
    9: (-1.305624, -5.714542e-05, -5.616452e-05, 6.06468e-07, -7.390165e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857565B2/embodiment-6")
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
