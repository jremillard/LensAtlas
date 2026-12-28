"""US11209623B2/embodiment-1: miniature camera lens, 6 elements, 3.611 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.611 / 2.05
HALF_FIELD = 41.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.04, None),  # 1: stop
    (2.369, 0.248, (1.6713, 19.24)),
    (2.706, 0.03, None),
    (3.029, 0.554, (1.5449, 55.93)),
    (-3.657, 0.035, None),  # 5
    (4.479, 0.294, (1.6713, 19.24)),
    (2.228, 0.462, None),
    (-3.218, 0.23, (1.651, 21.51)),
    (-8.368, 0.214, None),
    (-7.666, 0.655, (1.5449, 55.93)),  # 10
    (-1.048, 0.466, None),
    (-33.299, 0.307, (1.5449, 55.93)),
    (1.265, 0.837, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.0665, -7.6843e-02, -2.3618e-01, 5.4197e-01, -2.6659e-01, -1.7884e+00, 3.2385e+00, -1.6071e+00),
    3: (-4.6593, -1.2911e-01, -2.1771e-02, -3.3791e-02, -3.2986e-02, 8.9079e-02, 1.4678e-01, -1.7933e-01),
    4: (2.9002, -1.5226e-02, 4.8686e-02, -7.4883e-02, 1.1878e-01, 3.9784e-02, -1.2502e-01, 3.5256e-02),
    5: (0.91508, 1.8585e-02, -4.8519e-02, 4.1861e-02, 2.1102e-02, 3.8529e-03, -5.4719e-02, 4.1275e-02),
    6: (0.0, -6.0329e-02, -8.3424e-02, 4.5831e-02, 3.2186e-02, -1.269e-02, -1.0556e-01, 1.0191e-01),
    7: (-5.1069, 2.7036e-03, -4.3754e-02, 2.4899e-02, 3.277e-02, -2.6988e-02, -5.1563e-02, 3.5794e-02),
    8: (3.3374, -1.9167e-01, 1.8047e-02, 4.1822e-02, 1.875e-02, 4.209e-02, 6.3625e-02, -1.0137e-01),
    9: (0.0, -2.4148e-01, 6.2047e-03, 1.9198e-02, 2.0839e-02, 1.3792e-02, 1.8975e-03, -1.8557e-03),
    10: (33.823, -6.838e-02, -7.3308e-02, 2.8357e-02, 2.0987e-03, -4.9209e-03, 2.556e-03, -2.9641e-03),
    11: (-3.1686, -5.3643e-02, 1.3316e-02, -2.1518e-03, -5.1425e-03, 5.1999e-04, 6.5166e-04, 1.47e-05),
    12: (0.0, -5.233e-02, 1.277e-02, -1.2952e-03, 7.6942e-05, -3.1942e-06, -1.6699e-07, 2.6496e-08),
    13: (-6.9435, -4.4436e-02, 8.8704e-03, -1.3342e-03, 9.3832e-05, -1.0888e-06, -3.6856e-07, 2.2603e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209623B2/embodiment-1")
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
