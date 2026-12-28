"""US12061320B2/embodiment-1: miniature camera lens, 9 elements, 8.019 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.019 / 1.9
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.589, None),  # 1: stop
    (3.967, 0.594, (1.5444, 55.82)),
    (6.861, 0.397, None),
    (6.564, 0.4, (1.5346, 55.69)),
    (5.724, 0.1, None),  # 5
    (6.21, 0.4, (1.67, 19.39)),
    (6.341, 0.379, None),
    (36.147, 0.4, (1.67, 19.39)),
    (8.65, 0.222, None),
    (5.018, 1.8, (1.5444, 55.82)),  # 10
    (-13.882, 0.413, None),
    (-10.135, 0.5, (1.5661, 37.71)),
    (-22.08, 0.244, None),
    (4.474, 0.5, (1.6153, 25.94)),
    (4.345, 0.361, None),  # 15
    (4.542, 0.638, (1.5346, 55.69)),
    (13.722, 1.211, None),
    (-16.382, 0.605, (1.5346, 55.69)),
    (4.083, 0.335, None),
    (INF, 0.31, (1.5168, 64.17)),  # 20
    (INF, 0.78, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.017259, 1.0727e-03, -2.3555e-04, 4.5829e-05, -6.253e-06, 2.679e-07, 0.0, 0.0, 0.0, 0.0),
    3: (-8.6398, 3.4123e-03, -1.077e-03, 1.0189e-05, 1.9381e-05, -8.2627e-07, 0.0, 0.0, 0.0, 0.0),
    4: (-28.306, 3.2744e-03, -6.3897e-04, -1.3622e-03, 4.3057e-04, -3.4937e-05, 0.0, 0.0, 0.0, 0.0),
    5: (-27.295, -2.3713e-02, 2.0183e-02, -8.6964e-03, 1.6959e-03, -1.2167e-04, 0.0, 0.0, 0.0, 0.0),
    6: (-15.119, -3.3102e-02, 2.1316e-02, -7.3534e-03, 1.2058e-03, -7.7281e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-25.049, -4.3418e-03, -5.6119e-04, 3.1105e-05, -2.2016e-04, 9.0803e-05, -1.8209e-05, 1.8149e-06, -4.9127e-08, -4.3965e-09),
    8: (91.645, -3.7255e-03, -6.8092e-03, 1.4614e-03, -1.1314e-04, -2.4261e-06, 0.0, 0.0, 0.0, 0.0),
    9: (9.507, -6.819e-03, -4.0867e-03, 1.3869e-03, -1.8573e-04, 8.4733e-06, 0.0, 0.0, 0.0, 0.0),
    10: (-6.5908, 6.237e-04, 5.2586e-05, 3.7924e-06, -1.8239e-05, 1.76e-06, 0.0, 0.0, 0.0, 0.0),
    11: (-18.094, -6.3718e-03, 9.2316e-04, -2.0085e-04, 1.6685e-05, -1.5329e-07, 0.0, 0.0, 0.0, 0.0),
    12: (-99.999, -1.2021e-02, 5.1199e-03, -1.4611e-03, 2.3103e-04, -1.6804e-05, 4.3406e-07, 0.0, 0.0, 0.0),
    13: (41.676, -1.6026e-02, 7.7114e-03, -2.2273e-03, 3.5395e-04, -2.8004e-05, 8.5438e-07, 0.0, 0.0, 0.0),
    14: (-14.094, -1.8252e-02, 5.0881e-03, -1.1613e-03, 1.0305e-04, -2.8198e-06, 0.0, 0.0, 0.0, 0.0),
    15: (-4.1545, -3.0624e-02, 6.7464e-03, -1.1303e-03, 9.083e-05, -2.4045e-06, 0.0, 0.0, 0.0, 0.0),
    16: (-2.1844, -8.0545e-03, -1.161e-04, -1.0174e-04, 8.4386e-06, -3.8299e-07, 0.0, 0.0, 0.0, 0.0),
    17: (9.5719, 1.4119e-02, -3.2864e-03, 2.8051e-04, -1.1245e-05, 1.6375e-07, 0.0, 0.0, 0.0, 0.0),
    18: (6.36, -2.0065e-02, 2.5432e-03, -1.6647e-06, -5.0156e-05, 1.0261e-05, -1.0597e-06, 6.0049e-08, -1.7785e-09, 2.1652e-11),
    19: (-1.1263, -2.5811e-02, 4.2415e-03, -5.784e-04, 5.9444e-05, -4.4139e-06, 2.239e-07, -7.2519e-09, 1.3418e-10, -1.0728e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12061320B2/embodiment-1")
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
