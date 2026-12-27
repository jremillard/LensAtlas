"""US11906703B2/embodiment-3: miniature camera lens, 9 elements, 6.734 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.734 / 2.42
HALF_FIELD = 41.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.768, None),  # 1: stop
    (2.972, 0.743, (1.5444, 56.43)),
    (4.848, 0.072, None),
    (5.348, 0.45, (1.5444, 56.43)),
    (10.804, 0.05, None),  # 5
    (4.675, 0.3, (1.68, 18.4)),
    (3.696, 0.75, None),
    (17.759, 0.461, (1.5444, 56.43)),
    (17.688, 0.253, None),
    (68.543, 0.436, (1.5444, 56.43)),  # 10
    (-7.407, 0.141, None),
    (-5.181, 0.436, (1.6032, 28.29)),
    (-10.055, 0.055, None),
    (-10.153, 0.4, (1.645, 22.5)),
    (-25.974, 0.349, None),  # 15
    (3.417, 0.66, (1.5444, 56.43)),
    (99.207, 1.385, None),
    (-6.052, 0.682, (1.5444, 56.43)),
    (4.528, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),  # 20
    (INF, 0.166, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.076366, 1.0317e-04, 1.2948e-06, 8.5477e-05, -2.8709e-05, 2.6586e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-4.3071, -1.1619e-03, -5.5231e-03, 1.8353e-03, -2.2886e-05, -1.0233e-04, 2.9504e-05, -2.8451e-06, 0.0, 0.0),
    4: (-7.2577, 4.9183e-03, -8.1902e-03, 3.6446e-03, -6.8621e-04, 7.9604e-05, -2.0511e-06, 0.0, 0.0, 0.0),
    5: (-10.0, -1.3922e-02, 1.3718e-02, -6.7284e-03, 2.2411e-03, -5.3917e-04, 8.4578e-05, -5.2879e-06, 0.0, 0.0),
    6: (-3.4105, -3.231e-02, 1.5717e-02, -5.2816e-03, 6.4403e-04, 9.5744e-05, -2.1177e-05, 0.0, 0.0, 0.0),
    7: (1.5485, -2.4525e-02, 4.4148e-03, 1.3034e-04, -7.188e-04, 2.7854e-04, -2.7285e-05, 0.0, 0.0, 0.0),
    8: (5.9483, -1.4382e-02, 3.6462e-03, -4.4171e-03, 1.7957e-03, -4.5649e-04, 3.3238e-05, 4.678e-06, 0.0, 0.0),
    9: (2.8697, -2.8859e-02, 1.6204e-02, -1.5158e-02, 7.4477e-03, -2.2304e-03, 3.372e-04, -1.8085e-05, 0.0, 0.0),
    10: (10.0, -3.2424e-02, 5.1865e-04, 6.2322e-03, -1.1423e-02, 7.0978e-03, -2.1474e-03, 3.2382e-04, -1.9321e-05, 0.0),
    11: (1.2928, 8.329e-03, -3.9865e-02, 2.7617e-02, -1.5333e-02, 6.0895e-03, -1.422e-03, 1.7227e-04, -8.3326e-06, 0.0),
    12: (0.38207, 2.147e-02, -5.3155e-02, 3.7752e-02, -1.399e-02, 3.1352e-03, -4.2465e-04, 3.211e-05, -1.0716e-06, 2.8996e-09),
    13: (8.58, 6.8238e-03, -5.1799e-02, 4.5132e-02, -2.0416e-02, 5.3857e-03, -8.4591e-04, 7.7752e-05, -3.8508e-06, 7.8803e-08),
    14: (9.3798, 2.0091e-02, -2.1176e-02, 1.761e-02, -9.6771e-03, 3.0798e-03, -5.8071e-04, 6.4743e-05, -3.9542e-06, 1.0191e-07),
    15: (8.2317, -1.5244e-02, 1.4837e-02, -7.85e-03, 2.1575e-03, -3.5519e-04, 3.7053e-05, -2.4095e-06, 8.9114e-08, -1.4311e-09),
    16: (-0.6749, -1.9178e-02, 2.6709e-03, -4.6925e-04, 7.5804e-05, -1.1878e-05, 1.195e-06, -6.607e-08, 1.8599e-09, -2.1011e-11),
    17: (10.0, 1.7974e-02, -7.4942e-03, 1.9663e-03, -3.2572e-04, 3.2529e-05, -1.9607e-06, 6.9843e-08, -1.3511e-09, 1.0904e-11),
    18: (-8.973, -3.1291e-02, 5.6311e-03, -6.4979e-04, 6.4945e-05, -4.9725e-06, 2.5158e-07, -7.7447e-09, 1.3131e-10, -9.4284e-13),
    19: (-0.7093, -3.1537e-02, 5.8865e-03, -8.4544e-04, 8.6532e-05, -6.113e-06, 2.8555e-07, -8.3741e-09, 1.3936e-10, -1.0013e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11906703B2/embodiment-3")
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
