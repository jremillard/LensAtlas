"""US10877247B2/embodiment-3: miniature camera lens, 6 elements, 3.652 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.652 / 2
HALF_FIELD = 43.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.131, None),  # 1: stop
    (2.245, 0.293, (1.5043, 68.97)),
    (3.654, 0.047, None),
    (4.505, 0.62, (1.581, 61.02)),
    (18.135, 0.039, None),  # 5
    (5.252, 0.259, (1.6244, 21)),
    (2.669, 0.219, None),
    (7.626, 0.312, (2.1811, 69.01)),
    (-32.098, 0.527, None),
    (-3.517, 0.419, (1.521, 69.01)),  # 10
    (-6.247, 0.212, None),
    (1.723, 1.062, (1.5056, 45.7)),
    (1.580101, 0.446, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.44, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.43621, -2.50539e-02, -9.710602e-03, -1.9640179e-02, 1.2216445e-02, -9.110507e-03, 5.654016e-03, -1.32e-03),
    3: (7.4373, -2.9397588e-02, -4.5624904e-02, 3.4374365e-02, 3.207284e-03, -1.358333e-02, 3.989105e-03, -1.651935e-03),
    4: (7.2051, 3.7146025e-02, -3.2723337e-02, 9.688847e-03, 3.9077008e-02, -3.0347951e-02, -3.184851e-03, 8.20211e-04),
    5: (-11190.0, -2.3323519e-02, 2.0822993e-02, -1.4371492e-01, 6.5755512e-02, 1.4559881e-02, -1.2668012e-02, 1.282378e-03),
    6: (2.8565, -1.259869e-01, -3.758634e-03, -3.5958137e-02, -3.1242626e-02, 8.7694726e-02, -3.152096e-02, 1.489356e-03),
    7: (-13.279, -2.8413213e-02, 4.1875173e-02, -1.2372034e-01, 1.9768093e-01, -1.3026771e-01, 3.1903091e-02, 3.04228e-04),
    8: (-253.5, 5.289899e-03, -1.9209152e-02, 6.49496e-02, -5.630988e-02, -1.722243e-03, 2.528103e-02, -9.204838e-03),
    9: (-12241.0, -1.974817e-03, -7.5907031e-02, 1.2495172e-01, -9.787157e-02, 4.1919602e-02, -6.852697e-03, -2.99e-04),
    10: (-34.982, 1.5965448e-01, -2.8879871e-01, 3.9175795e-01, -4.398956e-01, 3.0450166e-01, -1.16e-01, 1.8e-02),
    11: (-6.4856, -9.2811471e-02, 2.1262293e-01, -2.6293007e-01, 1.7423018e-01, -6.5277451e-02, 1.267435e-02, -9.8e-04),
    12: (-14.987, -9.2811471e-02, 3.1047894e-02, -3.119529e-03, 6.84922e-05, 4.48808e-05, 8.71875e-07, -1.44e-06),
    13: (-8.1775, -1.3772181e-01, 1.5649793e-02, -2.685844e-03, 1.84e-04, 2.89e-06, -6.46e-07, -2.99e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10877247B2/embodiment-3")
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
