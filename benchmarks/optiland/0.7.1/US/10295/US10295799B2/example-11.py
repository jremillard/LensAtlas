"""US10295799B2/example-11: miniature camera lens, 4 elements, 6.69 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.69 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.4468, 2.6, (1.90366, 31.31)),  # 1
    (INF, 0.45, None),
    (-5.1516, 0.8, (1.6336, 23.61)),
    (4.5142, 0.3, None),
    (INF, 0.7, None),  # 5: stop
    (-4.1892, 1.5209, (1.53114, 55.44)),
    (-3.9776, 0.1, None),
    (2.8318, 3.0, (1.53114, 55.44)),
    (-109.2822, 1.2, None),
    (INF, 1.0, (1.5168, 64.2)),  # 10
    (INF, 2.4257, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 2.1253833e-02, -6.9377651e-02, 1.1754122e-01, -1.1295246e-01, 5.7845558e-02, -1.2531969e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, 2.0035781e-03, 1.8355296e-02, -1.2555852e-01, 1.3604802e-01, -6.6633174e-02, 7.9496932e-03, 4.0732216e-04, 6.7002056e-04, 3.5740774e-04, 4.5984776e-05, -4.8086223e-05, -4.2917095e-05, -4.9114816e-05, -1.0845443e-05, -2.5002837e-06, 4.5661386e-06, 4.0263803e-06, -8.43704e-07),
    7: (-1.0, -9.2969481e-02, 4.0710493e-02, -2.4521762e-02, 2.2087781e-02, -1.4280318e-02, 3.1527749e-03, 5.4616528e-05, 2.517711e-05, -6.8785363e-06, -1.1788663e-05, -2.9265695e-06, -1.9875389e-06, -3.3425092e-08, -9.7531463e-08, 3.4127173e-07, 5.9301006e-08, -4.9378497e-09, -1.5236796e-08),
    8: (0.1600226, -8.7771835e-02, 2.0074535e-02, 2.2984189e-02, -1.7270576e-02, 2.5165439e-03, 3.4951598e-04, 7.2759816e-05, -1.9873366e-06, -2.4952922e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 2.192489e-03, -3.2887883e-03, -6.8661731e-04, 1.2219516e-03, -1.2147368e-04, -2.5247503e-05, -1.0060383e-05, -3.5199431e-06, 2.5158087e-07, 1.4966181e-06, 1.0935638e-06, 4.8170655e-07, 1.6301883e-08, -1.4923426e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295799B2/example-11")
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
