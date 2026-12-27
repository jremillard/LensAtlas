"""US11733492B2/embodiment-3: wide-angle lens, 7 elements, 4.454 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.454 / 1.9
HALF_FIELD = 47.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.185, None),  # 1: stop
    (-3.413, 0.461, (1.5444, 55.82)),
    (-3.248, 0.03, None),
    (2.358, 0.545, (1.5444, 55.82)),
    (4.3, 0.497, None),  # 5
    (110.605, 1.04, (1.5444, 55.82)),
    (-3.697, 0.376, None),
    (-3.335, 0.522, (1.67, 19.39)),
    (58.329, 0.3, None),
    (-10.542, 0.778, (1.5661, 37.71)),  # 10
    (-13.026, 0.03, None),
    (2.485, 0.7, (1.5346, 55.69)),
    (-304.846, 0.218, None),
    (1.515, 0.55, (1.5346, 55.69)),
    (1.004, 0.6, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.572, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.72469, 4.2523e-02, -1.5007e-02, 1.0482e-02, -5.088e-03, 1.7411e-03, -4.0598e-04, 6.14e-05, -5.4009e-06, 2.0967e-07),
    3: (0.60303, 5.3263e-02, -1.8359e-02, 1.692e-02, -1.2451e-02, 7.1501e-03, -2.8842e-03, 7.5646e-04, -1.1432e-04, 7.5693e-06),
    4: (0.22545, -2.0052e-02, 1.7232e-02, -3.0511e-02, 5.0709e-02, -5.8284e-02, 4.3418e-02, -2.005e-02, 5.1859e-03, -5.7038e-04),
    5: (-1.3072, -5.0594e-02, 4.3483e-02, -8.2395e-02, 1.6745e-01, -2.497e-01, 2.4025e-01, -1.4079e-01, 4.5628e-02, -6.258e-03),
    6: (-150.0, -1.499e-02, -2.8269e-02, 8.0682e-02, -1.7301e-01, 2.3295e-01, -2.0113e-01, 1.0654e-01, -3.1586e-02, 3.9947e-03),
    7: (-6.0568, -5.6178e-02, -4.8715e-03, 3.1346e-02, -5.1062e-02, 4.7621e-02, -2.9204e-02, 1.1254e-02, -2.463e-03, 2.3185e-04),
    8: (2.9979, -1.1722e-01, 4.0393e-02, -7.6615e-03, -3.4413e-03, 1.4883e-02, -1.7877e-02, 9.5614e-03, -2.3767e-03, 2.3005e-04),
    9: (150.0, -9.1512e-02, 6.8687e-02, -6.8871e-02, 5.106e-02, -2.4724e-02, 7.5438e-03, -1.4052e-03, 1.4715e-04, -6.5809e-06),
    10: (13.872, 2.2796e-03, 4.8479e-02, -6.481e-02, 4.2378e-02, -1.721e-02, 4.5444e-03, -7.6805e-04, 7.5753e-05, -3.2943e-06),
    11: (25.014, -1.497e-01, 1.1975e-01, -6.5393e-02, 2.4522e-02, -6.2971e-03, 1.1115e-03, -1.3048e-04, 9.2091e-06, -2.9435e-07),
    12: (-7.0595, 1.2394e-02, 3.7774e-03, -1.6033e-02, 8.7034e-03, -2.5001e-03, 4.3328e-04, -4.5072e-05, 2.5745e-06, -6.1733e-08),
    13: (-150.0, 1.5466e-01, -1.0045e-01, 3.3864e-02, -7.3595e-03, 1.0721e-03, -1.0367e-04, 6.3553e-06, -2.2283e-07, 3.3969e-09),
    14: (-2.8485, -1.105e-01, 2.0362e-02, -6.618e-04, -2.9794e-04, 5.3726e-05, -4.4047e-06, 1.9995e-07, -4.8561e-09, 4.9282e-11),
    15: (-2.6608, -8.376e-02, 2.5519e-02, -4.9285e-03, 6.3671e-04, -5.5799e-05, 3.2691e-06, -1.2218e-07, 2.6259e-09, -2.4644e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11733492B2/embodiment-3")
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
