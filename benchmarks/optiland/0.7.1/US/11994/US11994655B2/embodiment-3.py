"""US11994655B2/embodiment-3: miniature camera lens, 9 elements, 7.65 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.65 / 1.6
HALF_FIELD = 38.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.935, None),  # 1: stop
    (3.411, 0.731, (1.5444, 55.82)),
    (3.649, 0.179, None),
    (3.468, 0.67, (1.5444, 55.82)),
    (12.119, 0.446, None),  # 5
    (13.764, 0.3, (1.661, 20.53)),
    (6.69, 0.632, None),
    (-16.895, 0.602, (1.5444, 55.82)),
    (-6.662, 0.04, None),
    (-31.377, 0.833, (1.5661, 37.71)),  # 10
    (-7.743, 0.08, None),
    (-5.274, 0.4, (1.661, 20.53)),
    (-11.982, 0.657, None),
    (-23.28, 0.735, (1.5444, 55.82)),
    (-6.2, 0.05, None),  # 15
    (15.346, 1.165, (1.5661, 37.71)),
    (-156.759, 1.005, None),
    (-4.471, 0.5, (1.5346, 55.69)),
    (8.705, 0.6, None),
    (INF, 0.21, (1.5168, 64.17)),  # 20
    (INF, 0.244, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1865, 2.4441e-03, 3.7455e-05, 1.3668e-04, -2.9226e-05, 3.7448e-06, -2.2717e-07, 1.3816e-08),
    3: (-6.6955, 3.4762e-03, -3.185e-03, 1.0776e-03, -2.29e-04, 3.3392e-05, -2.7858e-06, 1.0424e-07),
    4: (-5.4402, 3.9795e-03, -3.1774e-03, 5.7757e-04, -7.2364e-05, 1.1775e-05, -1.5551e-06, 9.1913e-08),
    5: (-16.277, -2.5852e-04, -9.5588e-04, -5.8383e-05, 1.1892e-04, -3.6533e-05, 5.0543e-06, -2.691e-07),
    6: (-47.978, -3.9363e-03, -6.0125e-04, 7.3687e-04, -2.3879e-04, 2.1592e-05, 2.4339e-06, -4.0939e-07),
    7: (-0.49466, -1.97e-03, -3.9772e-04, 9.1447e-04, -3.4036e-04, 5.4859e-05, -2.1234e-06, -1.2627e-07),
    8: (24.247, -9.1636e-04, -4.0042e-04, -3.2785e-04, 1.3234e-04, 1.267e-05, -7.4168e-06, 6.1659e-07),
    9: (-2.6726, 1.3497e-02, -1.3179e-02, 5.6952e-03, -1.593e-03, 3.1295e-04, -3.5174e-05, 1.5785e-06),
    10: (62.555, 9.8501e-03, -1.1959e-02, 5.2721e-03, -1.3746e-03, 2.1635e-04, -1.8361e-05, 6.27e-07),
    11: (3.8959, 6.6977e-04, -1.6149e-03, 6.5889e-04, -2.0748e-04, 3.0785e-05, -1.8854e-06, 3.2723e-08),
    12: (-5.6877, 4.9053e-03, -1.4223e-03, -2.1594e-04, 1.2406e-04, -1.5179e-05, 4.4844e-07, 1.3404e-08),
    13: (3.3874, 1.7132e-03, 4.7358e-04, -9.7207e-04, 3.145e-04, -4.3375e-05, 2.7906e-06, -6.8682e-08),
    14: (22.241, -1.5803e-03, 1.0838e-03, -5.0298e-04, 9.3506e-05, -8.4685e-06, 3.6189e-07, -5.7049e-09),
    15: (-4.8022, 1.1165e-03, -3.5909e-04, 1.2822e-04, -1.9832e-05, 1.7014e-06, -7.6965e-08, 1.3837e-09),
    16: (-85.877, -7.2798e-04, -4.328e-04, 5.4343e-05, -5.8625e-06, 4.6889e-07, -1.8442e-08, 2.6491e-10),
    17: (-30.85, -1.7188e-03, 7.8941e-04, -2.1372e-04, 2.3795e-05, -1.3957e-06, 4.2344e-08, -5.1783e-10),
    18: (-1.0318, -6.5311e-04, 2.16e-04, -2.4566e-05, 2.3655e-06, -1.223e-07, 3.2761e-09, -3.6372e-11),
    19: (-8.8736, -2.0372e-03, -2.0351e-04, 3.6803e-05, -2.4254e-06, 8.2084e-08, -1.4426e-09, 1.0418e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11994655B2/embodiment-3")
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
