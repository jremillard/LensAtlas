"""US11402615B2/table-17: miniature camera lens, 7 elements, 5.482 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.482 / 1.43
HALF_FIELD = 39.275

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.775, None),  # 1: stop
    (2.41, 1.339, (1.5357, 74.64)),
    (7.469, 0.092, None),
    (4.685, 0.23, (1.661, 20.53)),
    (3.877, 0.616, None),  # 5
    (21.547, 0.268, (1.661, 20.53)),
    (5.944, 0.06, None),
    (11.046, 0.568, (1.5444, 55.82)),
    (33.411, 0.181, None),
    (2.528, 0.311, (1.6359, 23.82)),  # 10
    (2.706, 0.371, None),
    (2.774, 0.558, (1.5444, 55.82)),
    (-23.424, 0.55, None),
    (-4.175, 0.511, (1.5346, 55.69)),
    (3.77, 0.615, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.219, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.037161, 5.8219e-05, 1.757e-04, -6.7507e-04, 4.3127e-04, -1.7291e-04, 3.105e-05, -3.2312e-06),
    3: (-11.126, -3.2392e-02, 1.6424e-02, -6.0661e-03, 1.4919e-03, -3.5814e-04, 7.5855e-05, -8.1548e-06),
    4: (4.4044, -5.8417e-02, 2.9296e-02, -8.4761e-03, 2.7918e-03, -1.1615e-03, 3.4662e-04, -3.2989e-05),
    5: (5.1002, -3.1945e-02, 4.9082e-03, 2.237e-02, -2.8406e-02, 1.7335e-02, -5.5166e-03, 7.361e-04),
    6: (48.784, -5.0162e-02, 2.8325e-02, -5.4257e-02, 5.083e-02, -2.6708e-02, 7.1053e-03, -7.1747e-04),
    7: (-85.422, -3.9213e-02, 4.7513e-02, -7.359e-02, 5.2522e-02, -2.1896e-02, 5.1556e-03, -5.0736e-04),
    8: (9.6979, -4.8049e-02, 4.4282e-02, -4.3504e-02, 1.9439e-02, -4.0559e-03, 3.8199e-04, -9.96e-06),
    9: (-90.0, -5.8058e-02, 1.8325e-02, -1.1211e-02, 3.4193e-03, 1.1427e-04, -2.837e-04, 4.3892e-05),
    10: (-19.586, -2.0683e-02, -3.6221e-03, 1.4413e-02, -1.2157e-02, 4.095e-03, -6.4185e-04, 3.9105e-05),
    11: (-13.929, -7.5839e-02, 2.6159e-02, 5.8005e-03, -9.3112e-03, 3.1306e-03, -4.431e-04, 2.3194e-05),
    12: (-6.1618, 2.8219e-03, -5.3561e-02, 3.4424e-02, -1.1811e-02, 2.1324e-03, -1.9152e-04, 6.8431e-06),
    13: (48.362, 5.0172e-02, -6.4026e-02, 2.8712e-02, -7.2505e-03, 1.0303e-03, -7.5398e-05, 2.2012e-06),
    14: (-0.57985, -8.6469e-02, 2.3698e-02, -1.9246e-03, -5.3726e-05, 1.8883e-05, -1.1533e-06, 2.3646e-08),
    15: (-23.862, -5.4419e-02, 1.7175e-02, -3.1499e-03, 3.346e-04, -2.0991e-05, 7.2585e-07, -1.056e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11402615B2/table-17")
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
