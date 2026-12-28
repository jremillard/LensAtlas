"""US10996438B2/table-13: miniature camera lens, 5 elements, 5.29 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.29 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 23.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.5395, 0.9138, (1.546, 56.11)),  # 1
    (-4.0592, 0.0748, None),
    (-11.0061, 0.235, (1.666, 20.41)),
    (3.1052, 0.1281, None),
    (INF, 0.7943, None),  # 5: stop
    (-28.1509, 0.235, (1.546, 56.11)),
    (4.3482, 0.49, None),
    (-5.7766, 0.5778, (1.666, 20.41)),
    (-3.0779, 0.2748, None),
    (-2.8381, 0.3803, (1.546, 56.11)),  # 10
    (-32.7559, 0.3677, None),
    (INF, 0.2106, (1.517, 64.17)),
    (INF, 0.2677, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.5579, 1.5324e-02, -6.1635e-03, 3.5694e-02, -8.875e-02, 1.3528e-01, -1.3032e-01, 7.661e-02, -2.5634e-02, 3.6612e-03),
    2: (-59.8754, 3.97e-03, -2.8207e-02, 1.5623e-01, -3.6247e-01, 4.7349e-01, -3.849e-01, 1.9328e-01, -5.5263e-02, 6.9572e-03),
    3: (21.4878, -5.7449e-03, -1.0044e-01, 5.2359e-01, -9.2786e-01, 3.1155e-01, 1.5597e+00, -2.7985e+00, 1.9755e+00, -5.2873e-01),
    4: (-20.7191, -5.7335e-02, 1.3575e-01, -1.0082e+00, 6.6445e+00, -2.4436e+01, 5.2291e+01, -6.5128e+01, 4.3706e+01, -1.2172e+01),
    6: (-99.0, -4.5665e-01, -4.8836e-01, 7.8199e+00, -5.297e+01, 2.2376e+02, -5.9253e+02, 9.5621e+02, -8.58e+02, 3.2725e+02),
    7: (-88.9915, -2.9206e-01, -5.2057e-02, 1.3304e+00, -5.2741e+00, 1.5098e+01, -2.7298e+01, 2.9851e+01, -1.7792e+01, 4.3207e+00),
    8: (15.0833, -1.1606e-01, 1.9581e-01, -1.5513e+00, 4.9322e+00, -9.7733e+00, 1.2608e+01, -1.0189e+01, 4.7051e+00, -9.4788e-01),
    9: (-10.5228, -1.263e-01, 3.8321e-01, -1.2964e+00, 2.2242e+00, -2.2816e+00, 1.4679e+00, -5.9148e-01, 1.4079e-01, -1.5512e-02),
    10: (-10.5384, -2.8286e-01, 9.3346e-01, -2.2525e+00, 3.2091e+00, -2.7697e+00, 1.4671e+00, 4.6549e-01, 8.122e-02, -6.0015e-03),
    11: (99.0, -2.1864e-01, 4.4156e-01, -7.7441e-01, 8.5727e-01, -5.9758e-01, 2.6332e-01, -7.1573e-02, 1.0988e-02, -7.2909e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10996438B2/table-13")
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
