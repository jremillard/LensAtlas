"""US10775592B2/embodiment-3: miniature camera lens, 6 elements, 4.14 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.14 / 1.9
HALF_FIELD = 40.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.188, None),  # 1: stop
    (2.603, 0.341, (1.731, 30)),
    (2.749, 0.046, None),
    (3.343, 0.563, (1.6183, 70)),
    (21.47, 0.046, None),  # 5
    (5.957, 0.313, (1.5774, 24.62)),
    (2.772, 0.214, None),
    (5.553, 0.342, (1.7597, 70)),
    (-95.265, 0.609, None),
    (-2.793, 0.25, (1.5634, 40)),  # 10
    (-7.319, 0.324, None),
    (1.178, 0.862, (1.591, 50.13)),
    (1.177301, 0.649, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.645, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.34617, -1.3023476e-02, 4.487874e-03, -1.3700595e-02, 1.4186568e-02, -9.807063e-03, 4.026308e-03, -8.98585e-04),
    3: (3.3004, -2.3462833e-02, -4.7673365e-02, 3.6480878e-02, 3.30182e-03, -1.4852796e-02, 3.151778e-03, -1.005454e-03),
    4: (4.7953, 1.4597571e-02, -4.3380374e-02, 8.99128e-04, 4.2649544e-02, -2.2782598e-02, -2.5358e-04, -5.62188e-04),
    5: (258.91, -1.7564025e-02, 1.041552e-02, -1.2355187e-01, 7.8436742e-02, 1.617067e-02, -1.483808e-02, -3.42991e-04),
    6: (17.826, -1.1316132e-01, 3.11992e-03, -3.9351996e-02, -3.4433868e-02, 8.5964521e-02, -3.0888705e-02, 8.81102e-04),
    7: (-27.809, -1.0572507e-02, 2.9798457e-02, -1.4243037e-01, 1.9794894e-01, -1.2721771e-01, 3.2079474e-02, -1.26782e-03),
    8: (-85.079, -2.7131463e-02, -6.507495e-03, 6.8924451e-02, -5.9832344e-02, -1.996571e-03, 2.6329364e-02, -1.0193212e-02),
    9: (962.12, -1.2185221e-02, -7.355078e-02, 1.2831081e-01, -9.694177e-02, 4.1535779e-02, -7.500804e-03, -2.65839e-04),
    10: (-29.665, 9.6071842e-02, -3.0034378e-01, 3.966953e-01, -4.365072e-01, 3.0540911e-01, -1.1618529e-01, 1.7812758e-02),
    11: (12.621, -1.4818897e-01, 2.1018292e-01, -2.6180718e-01, 1.7488738e-01, -6.5056622e-02, 1.27e-02, -9.57e-04),
    12: (-4.9547, -1.4818897e-01, 2.8817405e-02, -3.5601e-03, 2.88463e-05, 4.46e-05, 2.51e-06, -1.03e-06),
    13: (-3.9017, -1.2130353e-01, 1.7727742e-02, -2.740312e-03, 1.78701e-04, 2.24e-06, -7.37e-07, 1.56e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10775592B2/embodiment-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
