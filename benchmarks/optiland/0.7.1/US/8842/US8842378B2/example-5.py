"""US8842378B2/example-5: miniature camera lens, 4 elements, 4.798 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.798 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.699, 0.569, (1.5247, 56.2)),
    (-5.293, 0.1, None),
    (-3.408, 0.3089, (1.585, 29)),
    (11.287, 1.1659, None),  # 5
    (-1.697, 0.561, (1.585, 29)),
    (-1.958, 0.05, None),
    (1.39, 0.5596, (1.5247, 56.2)),
    (1.173, 0.7, None),
    (INF, 0.3, (1.51633, 64.12)),  # 10
    (INF, 0.9914, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.4749279, 3.47676e-04, -6.356825e-02, 1.175342e-01, -1.011567e-01, 0.0, 0.0, 0.0),
    3: (-41.56986, -2.68402e-02, -3.75827e-02, 8.23775e-02, -8.343967e-02, 0.0, 0.0, 0.0),
    6: (-9.739629, -1.223769e-01, 2.995828e-02, -5.331111e-02, -9.433028e-02, 1.673157e-02, 6.532112e-02, -4.486481e-02),
    7: (0.2161561, 2.297158e-02, 1.518263e-02, -2.936526e-02, 3.163314e-03, 2.74535e-03, 2.635187e-04, -2.468953e-05),
    8: (-3.207069, -1.521974e-01, 4.057291e-02, -4.701675e-05, -1.260621e-03, -3.69241e-05, 3.763761e-05, -1.774216e-06),
    9: (-2.976996, -1.374443e-01, 3.695446e-02, -3.644394e-03, -3.609778e-04, 6.57866e-05, 5.91832e-06, -1.434863e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8842378B2/example-5")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
