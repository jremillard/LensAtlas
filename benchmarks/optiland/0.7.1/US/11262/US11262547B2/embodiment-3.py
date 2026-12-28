"""US11262547B2/embodiment-3: miniature camera lens, 7 elements, 4.947 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.947 / 2
HALF_FIELD = 38.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.202, None),  # 1: stop
    (2.461, 0.353, (1.5444, 55.82)),
    (3.676, 0.048, None),
    (2.907, 0.424, (1.5444, 55.82)),
    (6.794, 0.367, None),  # 5
    (27.677, 0.893, (2.0017, 20.71)),
    (15.269, 0.08, None),
    (111.253, 0.232, (1.661, 20.53)),
    (10.598, 0.347, None),
    (4.405, 0.468, (1.6359, 23.82)),  # 10
    (2.23, 0.03, None),
    (2.278, 0.44, (1.5444, 55.82)),
    (3.666, 0.068, None),
    (1.685, 1.098, (1.5346, 55.69)),
    (2.064, 0.535, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.79, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15118, -2.3703e-02, -2.3955e-03, -9.5866e-03, -3.9872e-04, 5.4369e-04, 1.5192e-03, -6.5754e-04),
    3: (-45.831, -5.5664e-02, 3.3823e-02, -1.7144e-02, 8.2268e-03, -1.0677e-03, 2.2385e-04, -5.966e-04),
    4: (1.5427, -1.3641e-01, 8.2388e-02, -2.3521e-02, 9.0551e-03, -5.8633e-03, 2.3997e-03, -1.3632e-03),
    5: (-24.296, -6.5687e-02, -8.6219e-03, 6.1339e-02, -9.7491e-02, 7.6514e-02, -3.0814e-02, 4.7765e-03),
    6: (106.87, -8.8709e-02, 8.9167e-02, -1.5245e-01, 1.8257e-01, -1.1904e-01, 4.0799e-02, -5.4613e-03),
    7: (-1380.1, -1.0247e-01, 1.1027e-01, -1.8569e-01, 1.893e-01, -1.0177e-01, 2.8365e-02, -2.2745e-03),
    8: (126.59, -1.2206e-01, 9.9694e-02, -1.0835e-01, 6.8725e-02, -1.5963e-02, 1.6263e-03, 1.6535e-04),
    9: (-349.66, -3.6424e-02, 4.4227e-02, -2.8918e-02, 1.0221e-02, 5.9726e-04, -1.245e-03, 1.841e-04),
    10: (-304.22, 2.0963e-03, -1.8364e-02, 3.6979e-02, -4.2291e-02, 1.8915e-02, -3.8416e-03, 3.0554e-04),
    11: (-22.28, -8.9001e-02, 5.5392e-02, 1.5289e-02, -3.2641e-02, 1.4328e-02, -2.6957e-03, 1.9124e-04),
    12: (-5.6692, 2.3727e-02, -1.0281e-01, 9.0658e-02, -4.1338e-02, 9.7979e-03, -1.1598e-03, 5.6042e-05),
    13: (-60.627, 6.7464e-02, -1.269e-01, 7.6011e-02, -2.5267e-02, 4.7372e-03, -4.5789e-04, 1.7707e-05),
    14: (-7.555, -1.4882e-01, 4.7363e-02, -5.081e-03, -1.8774e-04, 8.7394e-05, -6.9321e-06, 1.7952e-07),
    15: (-2.7906, -9.0423e-02, 3.5245e-02, -8.288e-03, 1.1647e-03, -9.6655e-05, 4.4028e-06, -8.5676e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262547B2/embodiment-3")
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
