"""US10459195B2/example-3: wide-angle lens, 6 elements, 2.42 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.42 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.6664, 1.5, (1.64, 60.08)),  # 1
    (4.2222, 1.4904, None),
    (-58.8051, 1.5, (1.53112, 55.3)),
    (2.8236, 1.4958, None),
    (11.2727, 6.5218, (1.8919, 37.13)),  # 5
    (-10.5747, 0.3459, None),
    (INF, 0.9573, None),  # 7: stop
    (5.3412, 2.3529, (1.497, 81.61)),
    (-4.0035, 0.1024, None),
    (-275.4543, 1.5, (1.53112, 55.3)),  # 10
    (-3.8455, 0.1, None),
    (-3.2208, 1.506, (1.95906, 17.47)),
    (-7.2245, 3.0001, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-21121.444, -1.0421876e-18, 8.7389063e-03, 4.9040275e-03, -1.3676446e-03, -1.8580088e-03, 4.4834484e-04, 3.0431276e-04, -7.3564223e-05, -3.2113537e-05, 7.3337699e-06, 2.2258255e-06, -4.6484626e-07, -9.6650458e-08, 1.813389e-08, 2.3724518e-09, -3.9518255e-10, -2.4984199e-11, 3.6610448e-12),
    4: (0.0120456, -1.2223112e-17, 3.309714e-02, -3.4880653e-02, 3.7323115e-02, -4.9715039e-03, -2.1837771e-02, 9.1552861e-03, 6.15528e-03, -3.5928311e-03, -9.4385007e-04, 6.9075031e-04, 8.1843202e-05, -7.2081534e-05, -4.2473239e-06, 3.9219067e-06, 1.4645908e-07, -8.7325459e-08, -3.051337e-09),
    10: (-0.36796498, -3.4186835e-17, -3.6762644e-03, -5.5745274e-03, 3.1345948e-03, -1.3677035e-04, -4.7280595e-04, 2.5480785e-05, 3.7109931e-05, -1.6076051e-06, -1.7104351e-06, 5.4859112e-08, 4.7856787e-08, -1.0641667e-09, -7.9928029e-10, 1.1018144e-11, 7.3282236e-12, -4.7231865e-14, -2.838119e-14),
    11: (-0.0395467, 0.0, -2.6956034e-03, 3.8016175e-03, -4.5950501e-03, 1.1232858e-03, 9.2795821e-04, -4.9657092e-04, -7.9074282e-05, 7.0519739e-05, 1.9643751e-06, -5.2373882e-06, 1.5219977e-07, 2.176709e-07, -1.2950218e-08, -4.7937011e-09, 3.6980213e-10, 4.3624044e-11, -3.8220799e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10459195B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
