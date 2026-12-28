"""US10274702B1/embodiment-2: miniature camera lens, 7 elements, 3.809 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.809 / 2.2
HALF_FIELD = 38.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.07, None),  # 1: stop
    (42.585, 0.213, (1.6713, 19.24)),
    (15.9181, 0.028, None),
    (3.0962, 0.637, (1.8042, 46.5)),
    (-8.8992, 0.03, None),  # 5
    (10.2635, 0.213, (1.6713, 19.24)),
    (3.991, 0.639, None),
    (16.6564, 0.292, (1.8467, 23.78)),
    (6.6553, 0.14, None),
    (-4.0676, 0.938, (1.5352, 56.09)),  # 10
    (-0.9183, 0.03, None),
    (-2.3674, 0.21, (1.5352, 56.09)),
    (-13.1293, 0.03, None),
    (3.244, 0.734, (1.5352, 56.09)),
    (1.1167, 0.58, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-99.0, -1.0635e-01, 2.7154e-02, 2.0671e-02, -9.9328e-02, 2.7569e-01, -3.082e-01, 1.1825e-01),
    3: (83.857, -1.8988e-01, 1.7895e-01, -2.2801e-01, 4.3609e-01, -5.2739e-01, 3.2424e-01, -8.5665e-02),
    4: (-15.853, 7.7313e-03, 9.7028e-03, -4.5507e-03, -1.2179e-02, -8.0714e-03, 2.3595e-02, -2.1707e-02),
    5: (-96.589, -1.2588e-02, -2.6243e-01, 4.3027e-01, -3.5309e-01, 2.0663e-01, -1.3118e-01, 4.3297e-02),
    6: (0.0, -6.2241e-02, -2.9289e-01, 5.662e-01, -4.5721e-01, 2.8518e-01, -2.2089e-01, 8.6188e-02),
    7: (0.0, -8.0113e-02, -2.3428e-02, 7.4746e-02, -8.4819e-02, 6.494e-02, -5.9577e-02, 2.4076e-02),
    8: (99.255, -1.5306e-01, -7.0096e-03, -2.9283e-02, 2.2236e-02, 1.9133e-02, -3.4507e-02, 1.4958e-02),
    9: (8.4966, -1.2584e-01, 1.1148e-02, 2.4754e-03, 1.098e-03, 2.6532e-03, -5.5489e-04, 1.6253e-04),
    10: (3.5155, 1.6318e-02, 2.4283e-02, -7.6215e-03, -7.1819e-05, 8.1232e-04, -4.9593e-05, -9.9344e-05),
    11: (-3.2388, -6.8207e-02, 3.1698e-02, -8.9405e-04, -5.1548e-04, -1.2137e-04, -2.3044e-05, 1.0652e-06),
    12: (-30.659, -4.2963e-02, 9.0424e-04, 3.8613e-04, -7.9708e-05, 1.2005e-04, 1.9229e-05, -4.6072e-06),
    13: (36.062, -7.3043e-03, 8.5893e-04, 1.0343e-04, 2.6223e-05, 4.4926e-06, 3.8439e-07, 1.3381e-07),
    14: (-72.87, -1.2064e-03, -8.9705e-04, 3.0768e-05, 1.5466e-05, 1.4375e-06, 3.4727e-08, -5.2189e-08),
    15: (-7.2533, -1.978e-02, 3.2085e-03, -3.1034e-04, -1.9574e-06, 9.0677e-07, 1.7578e-07, -1.6341e-08),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10274702B1/embodiment-2")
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
