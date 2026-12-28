"""US9507127B2/example-14: camera lens, 7 elements, 4.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.83 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.682, 0.9, (1.5891, 61.1)),  # 1
    (3.9538, 2.8, None),
    (-13.7354, 3.5, (1.9037, 31.3)),
    (-7.7227, 0.3, None),
    (9.3, 2.3656, (1.5316, 55.5)),  # 5
    (-16.0593, 0.2, None),
    (INF, 0.7, None),  # 7: stop
    (-6.7169, 0.8, (1.6335, 23.6)),
    (9.0604, 0.6, None),
    (13.456, 2.8, (1.5316, 55.5)),  # 10
    (-8.3193, 0.1072, None),
    (6.4814, 3.75, (1.5891, 61.1)),
    (-10.8936, 0.88, None),
    (-9.2938, 0.8502, (1.6335, 23.6)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.58794, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (-1.22328258, -1.1777139e-03, -5.8035674e-05, -8.3419155e-06, -1.4191306e-07, 4.6906167e-09, 1.7609689e-09, 6.6249877e-10, -6.3471392e-11, 9.7534675e-13),
    6: (17.570847, 2.5769746e-03, -4.5458818e-04, 5.3581057e-06, 3.5571305e-07, 9.3070408e-08, 1.082421e-08, -1.5700239e-09, -3.2497655e-11, 5.1772793e-12),
    8: (-16.874785, 5.2018291e-03, -3.6889772e-04, -2.9720629e-06, 1.461683e-06, 9.3806375e-08, -2.4603117e-08, -1.122949e-09, 5.6732402e-10, -4.0217034e-11),
    9: (-1.0, -1.3193175e-04, 6.1057877e-04, -7.1968467e-06, 1.39676e-07, -4.377753e-08, -7.3856269e-09, 1.5278744e-09, 1.5836154e-10, -3.2571115e-11),
    10: (0.0, -8.3634504e-03, 9.4907494e-04, -2.4501313e-05, 9.6814795e-07, -2.5559814e-08, 6.67821e-10, 2.7324032e-11, 1.015509e-10, -1.7384098e-12),
    11: (-14.045935, -3.8039804e-03, 1.5372661e-04, -6.6093719e-06, -1.3881925e-08, -3.7096749e-09, -1.0553584e-09, -5.9068872e-11, -3.0957111e-12, 1.3333855e-12),
    14: (5.712809, -9.0642752e-04, -1.2290007e-05, 4.4523987e-06, -2.8630636e-07, 7.3852015e-08, 1.502862e-08, -3.3080073e-09, -9.9541232e-12, 1.8902135e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-14")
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
