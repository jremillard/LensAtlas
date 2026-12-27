"""US11402615B2/table-5: miniature camera lens, 7 elements, 5.495 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.495 / 1.43
HALF_FIELD = 39.365

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.775, None),  # 1: stop
    (2.425, 1.33, (1.5357, 74.64)),
    (7.405, 0.116, None),
    (4.458, 0.23, (1.661, 20.53)),
    (3.715, 0.597, None),  # 5
    (16.345, 0.251, (1.661, 20.53)),
    (7.062, 0.089, None),
    (9.663, 0.536, (1.5444, 55.82)),
    (31.564, 0.298, None),
    (3.352, 0.326, (1.6359, 23.82)),  # 10
    (2.769, 0.269, None),
    (2.623, 0.607, (1.5444, 55.82)),
    (-20.293, 0.607, None),
    (-4.158, 0.516, (1.5346, 55.69)),
    (3.99, 0.615, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.099, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.093927, -5.8265e-04, 4.9146e-04, -8.1478e-04, 4.2316e-04, -1.6638e-04, 3.2255e-05, -2.9057e-06),
    3: (-12.609, -3.2086e-02, 1.6719e-02, -5.8595e-03, 1.5212e-03, -3.6088e-04, 7.3127e-05, -7.957e-06),
    4: (4.427, -6.7061e-02, 3.3255e-02, -7.9745e-03, 2.6783e-03, -1.2226e-03, 3.3794e-04, -2.9384e-05),
    5: (4.1695, -4.2927e-02, 1e-02, 2.374e-02, -2.8715e-02, 1.7155e-02, -5.5212e-03, 7.6731e-04),
    6: (98.987, -4.6935e-02, 2.667e-02, -5.5784e-02, 5.0709e-02, -2.6552e-02, 7.152e-03, -7.4867e-04),
    7: (-54.096, -4.0448e-02, 4.6459e-02, -7.3666e-02, 5.2525e-02, -2.192e-02, 5.148e-03, -5.0429e-04),
    8: (-8.4923, -4.842e-02, 4.4823e-02, -4.3505e-02, 1.9417e-02, -4.0632e-03, 3.7983e-04, -8.0535e-06),
    9: (-90.0, -5.4992e-02, 1.7403e-02, -1.1459e-02, 3.4459e-03, 1.2929e-04, -2.8086e-04, 4.4347e-05),
    10: (-34.777, -1.9196e-02, -4.3513e-03, 1.4382e-02, -1.216e-02, 4.0952e-03, -6.4137e-04, 3.938e-05),
    11: (-18.052, -7.7345e-02, 2.6443e-02, 5.8281e-03, -9.3094e-03, 3.1306e-03, -4.4315e-04, 2.3177e-05),
    12: (-8.0833, 2.6057e-03, -5.38e-02, 3.4446e-02, -1.1807e-02, 2.1328e-03, -1.9148e-04, 6.8383e-06),
    13: (41.762, 5.028e-02, -6.3994e-02, 2.8714e-02, -7.2503e-03, 1.0303e-03, -7.5397e-05, 2.2008e-06),
    14: (-0.54879, -8.6519e-02, 2.3689e-02, -1.925e-03, -5.3731e-05, 1.8883e-05, -1.1531e-06, 2.3669e-08),
    15: (-26.393, -5.4568e-02, 1.7174e-02, -3.1499e-03, 3.3461e-04, -2.0991e-05, 7.2588e-07, -1.0562e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11402615B2/table-5")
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
