"""USRE46352E/example-4: miniature camera lens, 5 elements, 5.977 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.977 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.758, 0.53427, (1.5346, 56.3)),
    (59.9873, 0.08287, None),
    (9.8172, 0.3, (1.6142, 26)),
    (2.2598, 0.49985, None),  # 5
    (4.6361, 0.60038, (1.5346, 56.3)),
    (8.0048, 0.61367, None),
    (-1.6178, 0.47743, (1.5346, 56.3)),
    (-1.5926, 0.46474, None),
    (4.0915, 0.8981, (1.5346, 56.3)),  # 10
    (2.4733, 0.9, None),
    (INF, 0.21, (1.51633, 64.12)),
    (INF, 0.92015, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.3152569e-03, 1.31733e-02, 7.7191632e-04, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 3.231958e-02, 2.8036656e-02, -3.2979603e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 2.8140071e-02, 9.5468218e-03, -3.4624463e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -3.7529209e-02, -1.5021746e-02, 1.0801104e-02, -8.6227102e-03, 0.0, 0.0, 0.0),
    7: (0.0, -3.1957513e-02, -1.7064039e-02, -2.1703745e-03, -6.0001032e-03, 0.0, 0.0, 0.0),
    8: (0.0, 8.2909571e-02, -8.4515903e-02, 6.764526e-02, -3.3427795e-02, 0.0, 0.0, 0.0),
    9: (-0.7406305, 4.984731e-02, -2.2906063e-02, 1.8211377e-02, -5.1316845e-03, 4.6696366e-04, 0.0, 0.0),
    10: (0.0, -8.1469036e-02, 3.1668591e-02, -8.2919297e-03, 8.3175228e-04, 1.3683655e-04, -4.2038213e-05, 2.8326573e-06),
    11: (-10.88218, -3.7826192e-02, 1.2120123e-02, -3.4424448e-03, 6.054193e-04, -6.3639649e-05, 3.8587184e-06, -1.2352911e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("USRE46352E/example-4")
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
