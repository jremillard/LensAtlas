"""US11092782B2/embodiment-1: wide-angle lens, 7 elements, 2.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.99 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.0956, None),  # 1: stop
    (1.9424, 0.5333, (1.546, 56.11)),
    (10.379, 0.1, None),
    (8.9003, 0.24, (1.656, 21.52)),
    (4.2187, 0.1, None),  # 5
    (2.9284, 0.218, (1.656, 21.52)),
    (3.0582, 0.1, None),
    (3.2335, 0.2186, (1.656, 21.52)),
    (3.7748, 0.1, None),
    (-3.9793, 0.8529, (1.546, 56.11)),  # 10
    (-0.9363, 0.1, None),
    (3.8657, 0.28, (1.656, 21.52)),
    (2.2722, 0.1376, None),
    (2.9276, 0.3012, (1.546, 56.11)),
    (0.9163, 0.5982, None),  # 15
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.1951, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1287, -3.465e-02, 2.3763e-01, -2.2936e+00, 1.0991e+01, -3.041e+01, 4.4106e+01, -2.623e+01, 0.0, 0.0),
    3: (-98.1771, -8.1477e-02, -1.851e-01, -1.4569e-01, 4.467e-02, 2.6657e-01, -4.7196e-01, 4.774e-01, 0.0, 0.0),
    4: (-15.8186, -5.6292e-02, -3.5427e-02, -1.0455e+00, 3.0171e+00, -6.2839e+00, 7.4004e+00, -3.2727e+00, 0.0, 0.0),
    5: (-54.75, -1.3414e-04, 2.4524e-02, -3.7309e-01, 2.8785e-01, -2.3123e-01, 3.2472e-01, -1.5224e-01, 0.0, 0.0),
    6: (-16.8673, -1.6525e-01, 4.5296e-01, -2.3151e+00, 5.9779e+00, -9.5069e+00, 8.1813e+00, -2.7843e+00, 0.0, 0.0),
    7: (-32.8234, -6.2011e-02, 1.744e-01, -7.295e-01, 1.1192e+00, -8.735e-01, 3.2202e-01, -1.7554e-02, 0.0, 0.0),
    8: (-91.2429, 9.3202e-02, -1.0357e+00, 2.9454e+00, -5.1502e+00, 5.5519e+00, -3.3293e+00, 8.396e-01, 0.0, 0.0),
    9: (-20.9871, 5.6393e-02, -5.3398e-01, 1.13e+00, -1.5075e+00, 1.2679e+00, -5.9278e-01, 1.1668e-01, 0.0, 0.0),
    10: (-99.0, 3.2529e-02, 1.6914e-01, -5.5353e-01, 7.6587e-01, -5.3169e-01, 1.8481e-01, -2.6861e-02, 0.0, 0.0),
    11: (-2.9097, -1.87e-02, -3.074e-01, 8.2068e-01, -1.1226e+00, 8.8122e-01, -3.5204e-01, 5.5063e-02, 0.0, 0.0),
    12: (-86.2697, 2.2086e-01, -7.467e-01, 8.1107e-01, -3.464e-01, -2.3804e-01, 4.0207e-01, -2.2356e-01, 5.8242e-02, -5.9305e-03),
    13: (-39.5857, 4.5781e-01, -1.189e+00, 1.4867e+00, -1.2329e+00, 6.8379e-01, -2.4525e-01, 5.401e-02, -6.6001e-03, 3.4142e-04),
    14: (0.588, -2.3867e-01, 1.3131e-01, -1.5371e-01, 1.4971e-01, -8.1021e-02, 2.5107e-02, -4.4994e-03, 4.3615e-04, -1.7776e-05),
    15: (-4.8161, -2.1239e-01, 1.6761e-01, -9.3202e-02, 4.0218e-02, -1.3367e-02, 3.1036e-03, -4.5409e-04, 3.6958e-05, -1.2659e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092782B2/embodiment-1")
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
