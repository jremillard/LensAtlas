"""US11892604B2/embodiment-3: miniature camera lens, 8 elements, 8.231 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.231 / 2.4
HALF_FIELD = 21.575

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.528, None),  # 1: stop
    (2.856, 0.96, (1.5444, 55.82)),
    (-17.768, 0.084, None),
    (37.762, 0.341, (1.661, 20.53)),
    (-32.994, 0.064, None),  # 5
    (-18.135, 0.536, (1.5444, 55.82)),
    (-17.891, 0.051, None),
    (-3.911, 0.316, (1.64, 23.54)),
    (8.63, 0.074, None),
    (2.348, 0.872, (1.5661, 37.71)),  # 10
    (2.374, 0.991, None),
    (68.101, 0.402, (1.5444, 55.82)),
    (-45.176, 0.447, None),
    (-7.673, 0.765, (1.661, 20.53)),
    (-5.969, 0.657, None),  # 15
    (4.578, 0.596, (1.5346, 55.69)),
    (2.807, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.868, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.29379, -6.5683e-04, 2.5965e-04, -6.8891e-04, 9.2215e-04, -8.2742e-04, 4.62e-04, -1.5205e-04, 2.7396e-05, -2.056e-06),
    3: (-55.612, 1.0018e-02, -1.6412e-02, 2.0784e-02, -1.7626e-02, 1.0774e-02, -4.4773e-03, 1.1679e-03, -1.6749e-04, 9.7755e-06),
    4: (-97.412, 1.9852e-02, -3.6278e-02, 4.1898e-02, -4.0318e-02, 3.0455e-02, -1.5929e-02, 5.1689e-03, -9.2198e-04, 6.8642e-05),
    5: (56.121, 2.606e-02, -5.5557e-02, 6.4668e-02, -5.9896e-02, 4.5103e-02, -2.419e-02, 8.1291e-03, -1.5055e-03, 1.1656e-04),
    6: (-99.0, 5.7155e-03, -3.2149e-02, 4.97e-02, -4.3467e-02, 2.5735e-02, -9.5673e-03, 1.9011e-03, -1.2071e-04, -8.9456e-06),
    7: (54.461, -4.0528e-02, 2.563e-02, -9.0591e-03, 4.6506e-03, -6.9035e-03, 8.3104e-03, -5.151e-03, 1.5534e-03, -1.8225e-04),
    8: (-14.62, 5.7255e-02, -3.6647e-02, 1.2934e-02, 5.4398e-03, -1.1814e-02, 1.0491e-02, -5.7797e-03, 1.7619e-03, -2.2092e-04),
    9: (30.312, 2.4412e-02, 8.6566e-02, -1.8945e-01, 2.6392e-01, -2.5666e-01, 1.7286e-01, -7.6526e-02, 1.9932e-02, -2.3025e-03),
    10: (-12.608, 2.1716e-02, 1.9882e-02, -5.2001e-02, 7.9603e-02, -7.9128e-02, 5.2924e-02, -2.2895e-02, 5.7828e-03, -6.4535e-04),
    11: (-7.1876, 6.7133e-02, -4.4652e-02, 4.1886e-02, -3.5719e-02, 2.4565e-02, -1.1446e-02, 3.0736e-03, -3.2112e-04, -1.2899e-05),
    12: (43.375, 1.5759e-02, -2.6777e-02, 2.863e-02, -2.1546e-02, 1.1182e-02, -3.8917e-03, 8.6029e-04, -1.0869e-04, 6.0269e-06),
    13: (7.5827, 4.773e-02, -6.859e-02, 5.7053e-02, -3.3164e-02, 1.3361e-02, -3.6289e-03, 6.2792e-04, -6.2185e-05, 2.6779e-06),
    14: (-86.862, 4.2733e-02, -6.401e-02, 4.386e-02, -2.2486e-02, 8.4452e-03, -2.281e-03, 4.1759e-04, -4.5973e-05, 2.2796e-06),
    15: (1.2025, 4.7055e-02, -4.7156e-02, 2.6699e-02, -1.0801e-02, 3.0967e-03, -6.1883e-04, 8.1845e-05, -6.3936e-06, 2.2151e-07),
    16: (-10.201, -3.031e-02, -4.2465e-03, 6.4744e-03, -2.3808e-03, 4.9257e-04, -6.2533e-05, 4.8296e-06, -2.0917e-07, 3.9099e-09),
    17: (-11.793, -2.6675e-02, 1.2397e-03, 1.5048e-03, -5.9121e-04, 1.1849e-04, -1.476e-05, 1.1779e-06, -5.5797e-08, 1.1829e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892604B2/embodiment-3")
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
