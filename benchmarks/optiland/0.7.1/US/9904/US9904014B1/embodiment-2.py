"""US9904014B1/embodiment-2: miniature camera lens, 7 elements, 2.994 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.994 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.92839302, 5.803, (1.702, 41.15)),  # 1
    (11.47631436, 7.841, None),
    (18.81433042, 0.911, (1.882, 37.22)),
    (7.630116852, 8.965, None),
    (-21.08840147, 16.749, (1.923, 20.88)),  # 5
    (-17.7158751, 10.061, None),
    (INF, 0.2, None),  # 7: stop
    (9.66596437, 3.564, (1.583, 59.46)),
    (-11.21858218, 0.2, None),
    (-44.0820068, 0.863, (1.923, 20.88)),  # 10
    (10.49260784, 1.201, None),
    (9.186649337, 6.184, (1.553, 71.68)),
    (-18.41648295, 0.117, None),
    (14.07670086, 0.5, (1.643, 22.47)),
    (11.24405549, 4.84, None),  # 15
    (INF, 1.0, (1.517, 64.2)),
    (INF, 1.013, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3527462, -6.593757e-08, -1.293185e-09, -1.581778e-13, 5.317944e-16),
    2: (-0.2426472, -8.18669e-05, 2.119346e-07, 9.520071e-21, 5.727197e-25),
    3: (0.0, 1.232319e-05, -5.790714e-08, -3.350727e-10, -9.32801e-14),
    4: (0.0, 1.701808e-04, -1.775052e-06, -1.413708e-17, 5.362004e-22),
    5: (0.0, -6.398095e-05, -1.378056e-08, -7.174936e-10, 2.119181e-11),
    6: (-0.43883, 3.283548e-06, 6.446245e-08, -3.879021e-11, -2.394856e-12),
    8: (-1.0, -3.411462e-05, -1.301464e-06, 4.56241e-08, -2.025042e-09),
    9: (-0.8096204, 6.391967e-04, -9.887468e-06, 5.119961e-08, -4.804411e-10),
    10: (-0.7056286, 1.457768e-04, 3.878285e-06, -1.924083e-07, 2.094605e-09),
    11: (-0.8048996, -1.247646e-04, 1.082581e-06, 7.213805e-08, -3.340129e-09),
    12: (0.0, -8.467622e-05, -5.724168e-07, 8.990285e-08, -6.6713e-10),
    13: (0.0, 4.064439e-05, 4.123727e-08, -1.980924e-07, 3.987454e-09),
    14: (0.7996445, 2.135766e-04, -1.30963e-04, 2.516758e-06, -7.85001e-09),
    15: (0.2805483, 5.29117e-04, -1.500879e-04, 4.054295e-06, -2.706527e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9904014B1/embodiment-2")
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
