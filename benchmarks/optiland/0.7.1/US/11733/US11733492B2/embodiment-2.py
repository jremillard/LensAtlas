"""US11733492B2/embodiment-2: wide-angle lens, 7 elements, 4.668 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.668 / 1.85
HALF_FIELD = 46.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.116, None),  # 1: stop
    (-4.263, 0.38, (1.5444, 55.82)),
    (-3.144, 0.03, None),
    (2.644, 0.5, (1.5444, 55.82)),
    (3.117, 0.568, None),  # 5
    (14.037, 0.877, (1.5444, 55.82)),
    (-5.071, 0.373, None),
    (-4.439, 0.439, (1.67, 19.39)),
    (-11.27, 0.3, None),
    (-4.31, 0.784, (1.5661, 37.71)),  # 10
    (-47.199, 0.03, None),
    (2.318, 0.848, (1.5346, 55.69)),
    (-12.616, 0.672, None),
    (2.374, 0.55, (1.5346, 55.69)),
    (1.226, 0.6, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.34, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.0014, 3.2915e-02, -8.4577e-03, 6.0591e-03, -2.5281e-03, 6.6179e-04, -1.0798e-04, 1.0333e-05, -4.9187e-07, 5.5635e-09),
    3: (0.51563, 6.8144e-02, -3.1917e-02, 2.7531e-02, -1.7567e-02, 8.2638e-03, -2.7097e-03, 5.7904e-04, -7.172e-05, 3.8563e-06),
    4: (0.35061, -1.4235e-02, 7.7285e-03, -7.737e-03, 9.0387e-03, -5.9865e-03, 1.1536e-03, 7.7824e-04, -4.7974e-04, 7.7291e-05),
    5: (-1.4325, -6.8033e-02, 7.7557e-02, -1.1778e-01, 1.6559e-01, -1.6945e-01, 1.1556e-01, -4.9556e-02, 1.2121e-02, -1.2931e-03),
    6: (90.103, -1.8878e-02, -1.6457e-02, 3.9788e-02, -7.7187e-02, 9.2401e-02, -7.0353e-02, 3.2113e-02, -8.0159e-03, 8.2756e-04),
    7: (-6.9736, -4.8092e-02, -1.6757e-02, 3.4064e-02, -4.528e-02, 4.1589e-02, -2.5473e-02, 9.4767e-03, -1.9244e-03, 1.6197e-04),
    8: (3.3747, -7.831e-02, 2.2591e-02, -7.6027e-02, 1.111e-01, -7.6659e-02, 2.7061e-02, -4.2429e-03, 4.6283e-05, 4.1913e-05),
    9: (-150.0, -3.9693e-02, 4.2359e-02, -7.2724e-02, 6.6453e-02, -3.5226e-02, 1.1234e-02, -2.1173e-03, 2.1638e-04, -9.1441e-06),
    10: (-0.8715, 2.2355e-02, 5.367e-02, -7.4394e-02, 4.8367e-02, -1.9074e-02, 4.7475e-03, -7.2485e-04, 6.1703e-05, -2.2319e-06),
    11: (-150.0, -1.4175e-01, 1.0665e-01, -6.3602e-02, 2.8458e-02, -8.943e-03, 1.8986e-03, -2.5539e-04, 1.9407e-05, -6.2938e-07),
    12: (-10.402, 2.9673e-02, -6.9051e-03, -4.1538e-03, 2.4299e-03, -6.2443e-04, 9.2417e-05, -7.9007e-06, 3.4623e-07, -5.4793e-09),
    13: (1.2652, 1.3778e-01, -6.3219e-02, 1.6509e-02, -2.9157e-03, 3.5286e-04, -2.8633e-05, 1.4873e-06, -4.4685e-08, 5.8949e-10),
    14: (-2.5126, -7.7614e-02, 9.7976e-03, 4.1441e-04, -3.9243e-04, 7.7576e-05, -8.2399e-06, 5.0105e-07, -1.6404e-08, 2.2459e-10),
    15: (-2.7989, -5.2625e-02, 1.3072e-02, -2.274e-03, 2.5138e-04, -1.6914e-05, 6.5981e-07, -1.3383e-08, 1.0419e-10, -1.5758e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11733492B2/embodiment-2")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
