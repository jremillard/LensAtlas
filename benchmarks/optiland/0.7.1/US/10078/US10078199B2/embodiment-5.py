"""US10078199B2/embodiment-5: miniature camera lens, 7 elements, 2.702 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.702 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.73408454, 1.547, (1.565, 58)),  # 1
    (8.464920032, 2.744, None),
    (23.02512143, 1.286, (1.565, 58)),
    (6.009854895, 3.252, None),
    (14.65459432, 22.043, (1.661, 20.4)),  # 5
    (9.59565139, 1.158, None),
    (INF, -0.334, None),  # 7: stop
    (14.89294224, 5.21, (1.565, 58)),
    (-7.705173093, 0.164, None),
    (20.2234431, 0.88, (1.565, 58)),  # 10
    (34.80521751, 0.926, None),
    (6.636103697, 7.307, (1.565, 58)),
    (-7.393705694, 0.05, None),
    (-10.87069173, 2.048, (1.661, 20.4)),
    (16.40677615, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.42, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.618955, 2.411488e-05, -2.122651e-07, -2.623113e-09, 3.299972e-12),
    2: (-0.3031024, -2.768568e-04, -1.311467e-06, 4.363415e-08, -5.902469e-10),
    3: (0.7931451, 1.946455e-05, 5.468398e-07, -4.705487e-09, 1.243246e-10),
    4: (-0.2693259, 4.26255e-05, 2.720022e-06, -1.70758e-08, -5.1257e-09),
    5: (-1.425228, 3.412442e-05, 2.402337e-06, 4.901341e-08, -1.267717e-09),
    6: (2.770404, 5.446384e-04, 2.594212e-05, 2.621409e-06, -4.992981e-08),
    8: (-2.217054, -1.334809e-04, 1.048079e-05, 1.070173e-06, 2.190826e-08),
    9: (0.5648879, -5.69838e-05, 4.854988e-06, 7.211801e-08, -9.066195e-09),
    10: (3.306063, 1.572129e-04, 7.454665e-06, 2.970327e-07, 9.174876e-09),
    11: (44.53534, -3.735323e-04, -1.349042e-05, -1.793019e-07, 3.149129e-08),
    12: (-0.350385, -1.732954e-04, -1.029698e-05, -4.536958e-07, -3.42125e-08),
    13: (-4.948034, 2.301144e-03, -1.793859e-04, -2.120883e-05, 1.354472e-06),
    14: (1.72079, -1.396957e-03, -2.716891e-05, 1.91745e-05, -1.153436e-06),
    15: (-48.4048, -1.932055e-03, 3.988312e-04, 1.401473e-05, 5.815514e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10078199B2/embodiment-5")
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
