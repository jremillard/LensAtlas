"""US9507127B2/example-4: camera lens, 7 elements, 4.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.5671, 0.7999, (1.7725, 49.6)),  # 1
    (3.9995, 2.2, None),
    (-64.5178, 2.7, (1.9229, 20.9)),
    (-9.6381, 0.2497, None),
    (30.8617, 3.55, (1.618, 63.3)),  # 5
    (-7.0917, 0.2, None),
    (INF, 0.7496, None),  # 7: stop
    (-10.5844, 0.8, (1.9229, 18.9)),
    (10.8471, 0.6, None),
    (-82.7195, 3.0, (1.8061, 40.9)),  # 10
    (-7.0089, 0.1072, None),
    (7.6129, 3.6, (1.618, 63.3)),
    (-7.6128, 0.8502, None),
    (-5.4925, 0.8999, (1.6034, 38)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.80562, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, -1.3702487e-05, 7.9431611e-04, -1.1899369e-03, 2.1183448e-04, 4.6400135e-07, 6.5081839e-05, -3.555683e-05, 4.9959536e-06, 0.0),
    10: (0.0, -1.656006e-03, 4.7231665e-03, -4.9882551e-03, 1.5846179e-03, 6.2284621e-04, -4.902867e-04, 2.0449961e-05, 4.1227663e-05, -7.6257982e-06),
    11: (0.0, 2.1959441e-03, -2.9599396e-03, 1.1861529e-03, 5.2111461e-04, -5.6640934e-04, 9.398437e-05, 4.5098336e-05, -1.9218804e-05, 2.074127e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-4")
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
