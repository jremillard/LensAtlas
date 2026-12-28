"""US8605195B2/example-2: miniature camera lens, 4 elements, 4.891 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.891 / 2.8
HALF_FIELD = 35.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.954, 0.66, (1.5447, 56.2)),  # 1
    (-11.137, -0.014, None),
    (INF, 0.145, None),  # 3: stop
    (-17.768, 0.495, (1.632, 23.4)),
    (4.31, 0.893, None),  # 5
    (-4.507, 1.253, (1.5447, 56.2)),
    (-1.325, 0.454, None),
    (-5.629, 0.5, (1.5447, 56.2)),
    (1.87, 0.669, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.522424, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.41447, 8.2113e-04, -1.7183e-02, 1.7099e-02, -1.5795e-02, 0.0, 0.0),
    2: (-16.345, 3.1074e-02, -2.9083e-02, -1.2385e-02, 5.1158e-03, 0.0, 0.0),
    4: (50.0, 9.3526e-02, -5.0897e-02, -1.9591e-04, 2.5374e-02, -1.3008e-02, 0.0),
    5: (-1.0094, 8.4431e-02, 2.3185e-04, -3.3866e-02, 4.8761e-02, -1.7606e-02, 0.0),
    6: (-17.117, -4.0153e-02, -2.4438e-02, 2.8161e-02, -1.5547e-02, 3.7649e-03, 0.0),
    7: (-4.3889, -1.0654e-01, 5.3838e-02, -2.7179e-02, 8.5696e-03, -9.6812e-04, 0.0),
    8: (-39.177, -9.4171e-02, 2.5603e-02, -9.4067e-04, -4.8672e-04, 7.2963e-05, -3.2021e-06),
    9: (-10.009, -4.7981e-02, 1.1779e-02, -2.0554e-03, 2.1393e-04, -1.1453e-05, 2.3577e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8605195B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
