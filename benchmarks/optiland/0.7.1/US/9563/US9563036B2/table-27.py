"""US9563036B2/table-27: miniature camera lens, 4 elements, 2.602 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 2.602 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.56137, 0.38171, (1.5441, 56.06368)),  # 1: stop
    (8.67919, 0.06127, None),
    (INF, 0.32214, None),
    (-4.18777, 0.55905, (1.5441, 56.06368)),
    (-1.28128, 0.18224, None),  # 5
    (-0.49776, 0.34177, (1.6425, 22.45544)),
    (-0.89764, 0.03097, None),
    (1.05854, 0.87625, (1.5346, 56.04928)),
    (1.41631, 0.40577, None),
    (INF, 0.21, (1.5168, 64.13477)),  # 10
    (INF, 0.51339, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.706758, -2.69167e-02, -2.77792e-01, 1.66898e+00, -8.42648e+00, 2.55814e+01, -4.56047e+01, 3.35356e+01),
    2: (99.0, -1.32998e-01, 2.62372e-01, -2.14319e+00, 6.37998e+00, -1.26431e+01, 1.2524e+01, -4.95913e+00),
    4: (28.4329, -3.08525e-01, 1.32713e+00, -9.10404e+00, 2.90907e+01, -5.13915e+01, 4.32838e+01, -1.11707e+01),
    5: (-1.70758, -1.68528e-01, -1.48439e+00, 5.71121e+00, -1.28499e+01, 1.87544e+01, -1.58331e+01, 5.47973e+00),
    6: (-3.83499, -1.1016e+00, 1.86752e+00, -9.76525e-01, 1.60948e-01, -6.70051e-01, 7.96067e-01, -3.65905e-01),
    7: (-1.24082, -4.87334e-02, 8.80821e-02, 4.32119e-01, -5.85268e-01, 2.00849e-01, 6.41102e-02, -3.73888e-02),
    8: (-11.964, -4.41395e-02, -1.2209e-01, 1.60177e-01, -1.02654e-01, 3.61092e-02, -5.79879e-03, 1.9281e-04),
    9: (-5.05896, -5.77518e-02, -2.03495e-03, 1.42962e-02, -8.55909e-03, 2.27967e-03, -2.69472e-04, 9.06057e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9563036B2/table-27")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
