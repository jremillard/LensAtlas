"""US10078199B2/embodiment-3: miniature camera lens, 7 elements, 3.226 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.226 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.95864736, 1.297, (1.565, 58)),  # 1
    (5.992597791, 3.323, None),
    (20.63941977, 0.86, (1.565, 58)),
    (6.601472449, 3.313, None),
    (14.27378118, 21.473, (1.661, 20.4)),  # 5
    (10.87157017, 1.011, None),
    (INF, -0.955, None),  # 7: stop
    (8.940829904, 7.366, (1.565, 58)),
    (-9.240354508, 0.05, None),
    (416.7872696, 0.3, (1.661, 20.4)),  # 10
    (35.90119795, 0.05, None),
    (5.480558281, 7.935, (1.565, 58)),
    (4.954999519, 1.199, None),
    (4.661821736, 1.477, (1.565, 58)),
    (16.17088539, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.003, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.7471, 8.377367e-06, -4.622767e-07, -3.461925e-09, -3.969907e-12),
    2: (-0.3001143, -2.291188e-04, 9.454693e-08, 6.523069e-08, -1.545646e-09),
    3: (3.499667, -1.233213e-05, 2.611459e-07, -1.353632e-08, -1.663205e-10),
    4: (-0.3534181, 5.579657e-05, -5.499508e-06, 1.792546e-08, -3.650659e-09),
    5: (1.349835, -1.338106e-04, 6.276608e-08, 4.305331e-08, -5.934464e-10),
    6: (-0.336426, -2.631633e-04, 5.444066e-06, -6.75695e-08, 1.790256e-08),
    8: (-1.358782, -1.409107e-04, -6.724192e-06, 1.772319e-07, 2.105133e-09),
    9: (0.4606561, -5.006447e-05, -8.619704e-07, 7.171987e-08, -3.073243e-09),
    10: (50.0, -2.894463e-04, 1.270856e-06, 4.244776e-09, -6.199731e-10),
    11: (38.91651, -1.000502e-04, -3.195582e-06, -1.517354e-07, 9.374921e-10),
    12: (-0.25733, 2.021615e-06, -5.38978e-06, -3.072757e-08, -1.470649e-09),
    13: (-3.401933, 3.437801e-03, 6.596214e-05, 1.576595e-05, -1.424655e-07),
    14: (0.1604584, -4.162403e-03, -3.249781e-04, -5.816681e-06, -3.890479e-06),
    15: (-50.0, 4.238849e-04, -1.236021e-03, 5.408547e-05, -4.169966e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10078199B2/embodiment-3")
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
