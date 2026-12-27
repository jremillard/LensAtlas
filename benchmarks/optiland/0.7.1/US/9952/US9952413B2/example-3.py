"""US9952413B2/example-3: wide-angle lens, 7 elements, 2.43 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.43 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.2703, 1.5, (1.62041, 60.29)),  # 1
    (7.3647, 2.4435, None),
    (5.6889, 1.0, (1.53112, 55.3)),
    (1.7208, 2.5, None),
    (7.4379, 2.0, (1.72825, 28.46)),  # 5
    (-28.8448, 2.0, None),
    (INF, 0.2, None),  # 7: stop
    (-6.5627, 1.1815, (1.6336, 23.61)),
    (-62.8548, 0.2, None),
    (8.3671, 2.289, (1.603, 65.44)),  # 10
    (-4.537, 0.2, None),
    (6.7813, 2.5, (1.53112, 55.3)),
    (-3.6273, 0.2, None),
    (-4.2697, 0.9024, (2.00178, 19.32)),
    (-11.0611, 3.0177, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-6.5993745, -8.591186e-04, -2.8833981e-04, -2.56846e-05, 4.1298641e-06, 1.1928632e-06, 2.2249672e-08, -2.2210448e-08, 4.6176137e-12),
    4: (-1.053976116, -1.2433301e-03, -4.8292675e-05, -9.6864425e-06, -8.8699613e-06, -1.9275162e-06, -8.4730013e-08, -2.6071043e-08, -3.290412e-09),
    8: (9.000008, 1.8478184e-04, -2.5829554e-05, -9.7027597e-05, 1.807237e-04, 6.8700504e-05, -4.3744218e-05, 3.4279065e-05, 1.0767822e-04),
    9: (2.1637325, 7.3546893e-05, 1.9980084e-04, 1.3866345e-04, 7.1782422e-05, 1.9875168e-05, 2.9435508e-05, 1.0267295e-05, 4.5349252e-06),
    12: (-0.61606855, -1.4332845e-04, -7.5084191e-05, 2.267769e-05, 1.1011916e-05, 2.6876748e-06, 7.5835579e-07, 1.6630653e-07, 7.0067987e-08),
    13: (-2.6370641, -2.5578649e-05, 4.9990559e-04, 1.3268573e-04, -1.5343916e-05, -8.0642315e-06, -1.3199174e-07, 1.7648513e-07, 1.0880466e-08),
    14: (-0.15597637, 1.8182198e-03, 1.6043954e-04, 5.8802268e-05, 1.3904846e-05, 3.9183129e-06, -5.3007905e-07, -1.6489729e-07, -8.7907438e-08),
    15: (7.3120529, 1.8688281e-03, 6.8037532e-04, 8.8405854e-05, -7.184704e-06, -8.1256152e-06, 4.4955417e-06, 1.0110713e-06, 7.3809813e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952413B2/example-3")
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
