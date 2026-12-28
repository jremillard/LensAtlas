"""US11092782B2/embodiment-6: wide-angle lens, 7 elements, 3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.099, None),  # 1: stop
    (1.9436, 0.5211, (1.546, 56.11)),
    (5.9618, 0.1001, None),
    (5.6189, 0.24, (1.656, 21.52)),
    (5.6963, 0.1, None),  # 5
    (4.1503, 0.2087, (1.656, 21.52)),
    (3.286, 0.1138, None),
    (2.6638, 0.2123, (1.656, 21.52)),
    (3.0874, 0.1118, None),
    (-4.464, 0.8607, (1.546, 56.11)),  # 10
    (-0.9424, 0.1, None),
    (4.4719, 0.28, (1.656, 21.52)),
    (2.4389, 0.137, None),
    (2.9281, 0.2999, (1.546, 56.11)),
    (0.906, 0.5963, None),  # 15
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.1932, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.2379, -3.8047e-02, 2.4689e-01, -2.4118e+00, 1.173e+01, -3.2966e+01, 4.8574e+01, -2.9293e+01, 0.0, 0.0),
    3: (-99.0, -3.8343e-02, -4.569e-01, 6.818e-01, -1.6295e+00, 2.4159e+00, -2.0165e+00, 9.5396e-01, 0.0, 0.0),
    4: (-16.9263, -2.0473e-02, -3.0932e-01, -2.3212e-01, 1.5802e+00, -4.5064e+00, 5.9995e+00, -2.7822e+00, 0.0, 0.0),
    5: (-52.5609, 4.2792e-02, -2.706e-01, 3.0686e-01, -2.9303e-01, -2.1465e-01, 5.4694e-01, -2.3529e-01, 0.0, 0.0),
    6: (-20.082, -1.4369e-01, 4.3012e-01, -3.1063e+00, 9.3161e+00, -1.5265e+01, 1.2848e+01, -4.2473e+00, 0.0, 0.0),
    7: (-38.2002, -7.3632e-02, 3.4672e-01, -1.6897e+00, 3.5981e+00, -4.2243e+00, 2.6018e+00, -6.2987e-01, 0.0, 0.0),
    8: (-50.3252, 7.6659e-02, -8.0068e-01, 2.0848e+00, -3.4478e+00, 3.5481e+00, -2.0246e+00, 4.8519e-01, 0.0, 0.0),
    9: (-18.0138, 4.8795e-02, -4.6245e-01, 9.6168e-01, -1.292e+00, 1.1109e+00, -5.3105e-01, 1.0605e-01, 0.0, 0.0),
    10: (-99.0, 3.9449e-02, 1.6285e-01, -5.5638e-01, 7.946e-01, -5.7056e-01, 2.0279e-01, -2.9029e-02, 0.0, 0.0),
    11: (-2.925, -2.2654e-02, -2.5703e-01, 6.8752e-01, -9.4777e-01, 7.4975e-01, -2.9997e-01, 4.6837e-02, 0.0, 0.0),
    12: (-98.7973, 2.199e-01, -7.4353e-01, 7.7467e-01, -2.6405e-01, -3.4139e-01, 4.818e-01, -2.6046e-01, 6.756e-02, -6.9091e-03),
    13: (-38.8404, 4.7151e-01, -1.2342e+00, 1.553e+00, -1.2882e+00, 7.1232e-01, -2.5448e-01, 5.5812e-02, -6.7931e-03, 3.5006e-04),
    14: (0.5876, -2.4008e-01, 1.335e-01, -1.5724e-01, 1.5359e-01, -8.3399e-02, 2.5945e-02, -4.6701e-03, 4.5485e-04, -1.863e-05),
    15: (-4.9282, -2.1789e-01, 1.8527e-01, -1.1557e-01, 5.5327e-02, -1.9431e-02, 4.5962e-03, -6.7495e-04, 5.4992e-05, -1.8907e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092782B2/embodiment-6")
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
