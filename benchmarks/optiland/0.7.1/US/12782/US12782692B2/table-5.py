"""US12782692B2/table-5: wide-angle lens, 6 elements, 2.464 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.464 / 2.26
HALF_FIELD = 76.715

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -3.099, None),  # 1: stop
    (15.158, 0.584, (1.5362, 55.62)),
    (1.785, 0.807, None),
    (15.943, 0.383, (1.6613, 20.37)),
    (8.357, 1.406, None),  # 5
    (200.473, 1.609, (1.7292, 54.67)),
    (-2.898, 0.857, None),
    (6.62, 2.145, (1.5362, 55.62)),
    (-2.7, 0.005, None),
    (-2.7, 0.895, (1.6613, 20.37)),  # 10
    (10.731, 0.753, None),
    (1.971, 0.876, (1.5362, 55.62)),
    (5.271, 0.546, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.088, None),  # 15
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.773, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (12.1333, 4.9759e-02, -3.1845e-02, 9.9541e-03, -1.8999e-03, 2.3537e-04, -1.9053e-05, 9.7375e-07, -2.8522e-08, 3.6453e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.376593, 8.1357e-02, -1.5459e-02, -8.6965e-02, 1.0499e-01, -7.1355e-02, 3.2278e-02, -9.1672e-03, 1.4307e-03, -9.2348e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-28.1947, 6.6224e-02, -1.0799e-02, -4.781e-02, 8.9073e-02, -8.8326e-02, 5.8248e-02, -2.5647e-02, 7.0099e-03, -1.0577e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (9.3401, 6.8977e-02, 1.166e-02, -7.3819e-02, 1.4338e-01, -1.49e-01, 1.0177e-01, -4.6746e-02, 1.2645e-02, -1.4635e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-30.1905, 1.4328e-02, -3.469e-03, 1.1929e-04, 1.0314e-03, -8.4752e-04, 3.4575e-04, -7.9456e-05, 9.8251e-06, -5.1089e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-3.21246, -1.0015e-01, 4.8083e-02, 4.446e-03, -2.0687e-02, 1.2145e-02, -3.59e-03, 5.9962e-04, -5.4505e-05, 2.1345e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-3.21246, -1.0015e-01, 4.8083e-02, 4.446e-03, -2.0687e-02, 1.2145e-02, -3.59e-03, 5.9962e-04, -5.4505e-05, 2.1345e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-104.341, -5.7865e-02, 3.4166e-02, -1.3455e-02, 3.8865e-03, -8.6113e-04, 1.4594e-04, -1.7226e-05, 1.2135e-06, -3.767e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-8.29736, 4.9386e-02, -6.65e-02, 4.2161e-02, -1.7554e-02, 4.7179e-03, -7.2317e-04, 2.3412e-05, 1.3512e-05, -2.6861e-06, 1.9333e-07, 1.7877e-09, -1.2226e-09, 7.6317e-11, -1.6104e-12),
    13: (-5.7097, 1.4574e-03, -4.7684e-03, -4.9288e-03, 8.3461e-03, -5.6241e-03, 2.3082e-03, -6.4172e-04, 1.2579e-04, -1.7614e-05, 1.7537e-06, -1.2135e-07, 5.5478e-09, -1.5068e-10, 1.8404e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782692B2/table-5")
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
