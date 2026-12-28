"""US9341820B2/embodiment-2: miniature camera lens, 5 elements, 8.88 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -30.0
STOP = 1
EPD = 8.88 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.53, None),  # 1: stop
    (4.549, 2.583, (1.544, 55.9)),
    (-9.559, 0.504, None),
    (-2.484, 0.5, (1.639, 23.5)),
    (7.685, 0.2, None),  # 5
    (4.107, 0.674, (1.639, 23.5)),
    (-39.659, 0.185, None),
    (2.303, 0.708, (1.544, 55.9)),
    (4.208, 0.391, None),
    (-20.975, 0.913, (1.544, 55.9)),  # 10
    (28.436, 1.549, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 2.541, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1584, 6.3572e-04, -4.4595e-05, -3.2254e-05, 7.5913e-06, -1.0427e-06, 4.6052e-08, 0.0),
    3: (-43.57, 4.8378e-03, -3.123e-03, 6.8669e-04, -2.1563e-05, -1.7377e-05, 2.0265e-06, 0.0),
    4: (-8.9586, 1.6859e-02, -9.2693e-03, 4.2304e-03, -1.2293e-03, 2.1927e-04, -2.3958e-05, 1.2843e-06),
    5: (2.5013, -2.109e-02, 5.8186e-03, -4.9787e-04, -4.2278e-05, -1.4353e-05, 1.5481e-07, 5.0453e-07),
    6: (1.1842, -6.9882e-02, 1.6939e-02, -2.0971e-03, 2.2031e-05, 8.0748e-06, -1.5049e-06, 4.0675e-07),
    7: (-50.0, -2.7275e-02, 1.4484e-02, -5.139e-03, 1.4877e-03, -2.9738e-04, 3.5128e-05, -1.5322e-06),
    8: (-6.1392, 6.5688e-03, 9.8039e-03, -6.7248e-03, 2.2586e-03, -5.3074e-04, 7.6999e-05, -4.615e-06),
    9: (-15.701, -1.1786e-03, 1.4359e-02, -6.6193e-03, 3.0376e-03, -1.0896e-03, 1.9747e-04, -1.3375e-05),
    10: (-15.378, 9.1669e-03, 1.8322e-02, -9.0951e-03, 3.8962e-03, -1.1432e-03, 1.7691e-04, -1.0977e-05),
    11: (3.0, 2.0443e-02, 4.4605e-03, -2.2675e-03, 5.8146e-04, -4.3937e-05, -3.8702e-06, 7.2252e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341820B2/embodiment-2")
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
    lens.surfaces.add(index=len(table) + 1, radius=IMAGE_RADIUS)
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
