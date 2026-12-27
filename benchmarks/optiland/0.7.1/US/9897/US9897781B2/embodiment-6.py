"""US9897781B2/embodiment-6: miniature camera lens, 7 elements, 3.067 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.067 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.67095984, 1.476, (1.517, 64.2)),  # 1
    (8.183424912, 5.043, None),
    (-51.59334152, 1.806, (1.543, 56.5)),
    (4.3249064, 1.93, None),
    (8.728094302, 14.069, (1.565, 54.5)),  # 5
    (-8.405984377, 0.124, None),
    (INF, -0.074, None),  # 7: stop
    (4.591668312, 3.36, (1.565, 58)),
    (-8.995706994, 0.364, None),
    (-10.31325551, 0.624, (1.65, 21.4)),  # 10
    (3.575584091, 0.262, None),
    (4.468024598, 1.135, (1.565, 58)),
    (10.8142554, 2.089, None),
    (7.31101863, 1.488, (1.583, 30.2)),
    (39.29898088, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.007, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (14.04596, -1.480116e-06, -4.364534e-07, -2.071583e-09, 8.776142e-11, 3.819415e-12, -4.291027e-14),
    4: (-0.4266236, -1.616313e-04, -6.156245e-06, 4.192553e-07, 4.290674e-09, -3.273222e-10, -2.864748e-19),
    5: (-0.1098075, -2.443483e-04, -1.132062e-06, 2.188724e-07, 2.576816e-09, -1.061632e-10, -3.304118e-18),
    6: (-3.038984, -2.222242e-04, 6.133174e-05, -6.892997e-06, 3.796767e-07, -4.575342e-15, -1.229511e-18),
    8: (-0.5265998, 7.399341e-04, 9.665711e-05, -4.468368e-06, 5.318192e-07, -2.261712e-16, 1.028701e-18),
    9: (-13.17393, -1.341471e-03, -7.715309e-05, 5.783287e-05, -5.009515e-06, 2.848871e-17, 8.708729e-19),
    10: (-0.7930974, -4.3677e-03, 2.506131e-04, 4.220215e-05, -7.545835e-06, -1.251307e-16, -9.712229e-20),
    11: (-5.651496, 3.403175e-03, 1.212717e-04, -1.560631e-05, 2.708137e-06, 6.561279e-17, 3.301993e-18),
    12: (-8.867701, 2.537252e-03, 2.641491e-04, -2.388067e-05, 2.180702e-07, -2.757804e-16, -2.076635e-18),
    13: (-42.21424, 1.252886e-03, 3.80273e-04, 2.154311e-05, -3.817824e-06, 8.422195e-17, -6.921182e-18),
    14: (-6.215108, -9.810462e-04, -8.489692e-06, -1.0466e-06, -4.076224e-08, 1.600904e-11, 2.192944e-19),
    15: (-50.0, -1.258587e-03, -2.773735e-05, -6.303712e-07, -3.411779e-08, 3.933449e-11, -3.46165e-19),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9897781B2/embodiment-6")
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
