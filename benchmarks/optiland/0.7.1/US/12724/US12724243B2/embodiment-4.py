"""US12724243B2/embodiment-4: miniature camera lens, 7 elements, 8.38 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.38 / 1.65
HALF_FIELD = 41.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (3.472, 1.414, (1.4959, 81.65)),
    (10.621, 0.345, None),
    (9.236, 0.349, (1.67, 19.39)),
    (7.333, 0.6, None),  # 5
    (46.241, 0.351, (1.67, 19.39)),
    (17.919, 0.09, None),
    (17.681, 0.784, (1.5444, 55.82)),
    (-101.816, 0.905, None),
    (-8.495, 0.604, (1.5661, 37.71)),  # 10
    (26.468, 0.052, None),
    (2.368, 0.767, (1.5346, 55.69)),
    (6.995, 1.186, None),
    (4.894, 0.636, (1.5346, 55.69)),
    (2.388, 1.115, None),  # 15
    (INF, 0.31, (1.5168, 64.17)),
    (INF, 0.691, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.039108, 2.9588e-03, -7.0759e-03, 7.3993e-03, -4.3936e-03, 1.5784e-03, -3.5112e-04, 4.7292e-05, -3.537e-06, 1.127e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (1.4384, -1.332e-03, -5.374e-03, 5.9864e-03, -3.7839e-03, 1.464e-03, -3.5237e-04, 5.1568e-05, -4.2122e-06, 1.475e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.51254, -5.534e-03, -3.6184e-03, 4.7766e-03, -2.9949e-03, 1.2265e-03, -3.1441e-04, 4.8777e-05, -4.1949e-06, 1.5408e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.091475, 1.6023e-05, -1.1314e-02, 1.5908e-02, -1.2366e-02, 5.9951e-03, -1.812e-03, 3.3364e-04, -3.4334e-05, 1.5194e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (97.886, -7.6047e-03, 6.5449e-03, -9.1483e-03, 5.7133e-03, -2.1398e-03, 4.5417e-04, -4.4438e-05, 1.4399e-07, 2.0321e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (11.659, -5.3066e-03, 7.836e-03, -1.6299e-02, 1.3462e-02, -6.3099e-03, 1.7606e-03, -2.8677e-04, 2.5013e-05, -8.9587e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-0.84469, -2.5614e-03, -5.0938e-03, -2.9931e-04, 2.1554e-03, -1.2437e-03, 3.3938e-04, -4.6449e-05, 2.6788e-06, -2.3601e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (1011.7, -2.3989e-03, -1.2762e-03, -1.8782e-03, 1.4219e-03, -4.4551e-04, 6.9637e-05, -4.4468e-06, -7.7642e-08, 1.6128e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.2442, 2.7773e-02, -1.4725e-02, 2.8284e-03, 1.5735e-03, -1.376e-03, 4.4136e-04, -5.7563e-05, -5.5874e-06, 3.6154e-06, -6.8212e-07, 7.1732e-08, -4.4705e-09, 1.5434e-10, -2.2709e-12),
    11: (-28.692, -3.1516e-02, -1.6832e-03, 6.9268e-03, -3.7303e-03, 1.1304e-03, -2.2069e-04, 2.8278e-05, -2.2874e-06, 9.9763e-08, -3.1051e-10, -2.1304e-10, 1.1329e-11, -2.5378e-13, 2.1527e-15),
    12: (-6.2557, 7.3876e-03, -6.2927e-03, 1.9248e-03, -5.512e-04, 1.1625e-04, -1.6364e-05, 1.473e-06, -7.9914e-08, 2.2061e-09, -5.6909e-12, -1.0998e-12, 5.2099e-15, 7.9315e-16, -1.3185e-17),
    13: (-1.142, 3.0945e-02, -1.347e-02, 2.8651e-03, -4.3058e-04, 4.619e-05, -3.1767e-06, 7.077e-08, 1.1345e-08, -1.4851e-09, 9.2104e-11, -3.4777e-12, 8.1476e-14, -1.0963e-15, 6.5148e-18),
    14: (-1.0994, -5.7763e-02, 9.889e-03, -1.1842e-03, 8.5073e-05, -2.5345e-07, -6.5136e-07, 7.4662e-08, -4.6699e-09, 1.8907e-10, -5.1262e-12, 9.14e-14, -1e-15, 5.6762e-18, -9.956e-21),
    15: (-0.99551, -6.7599e-02, 1.6207e-02, -3.3868e-03, 5.5517e-04, -6.9008e-05, 6.3897e-06, -4.358e-07, 2.1747e-08, -7.8814e-10, 2.046e-11, -3.7029e-13, 4.4349e-15, -3.1591e-17, 1.0137e-19),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12724243B2/embodiment-4")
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
