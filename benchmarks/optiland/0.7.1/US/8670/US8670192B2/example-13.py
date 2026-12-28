"""US8670192B2/example-13: camera lens, 5 elements, 5.39 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.39 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-49.0584, 1.4375, (1.58913, 61.1)),  # 1
    (4.1188, 2.4024, None),
    (9.2203, 4.1894, (1.7725, 49.6)),
    (-8.1764, 1.6871, None),
    (INF, 2.4039, None),  # 5: stop
    (-4.2965, 0.8414, (1.61396, 25.5)),
    (9.2384, 0.1803, None),
    (5.1396, 2.2586, (1.53389, 56)),
    (-6.8954, 0.2404, None),
    (7.5892, 1.9232, (1.53389, 56)),  # 10
    (-17.2385, 3.0, None),
    (INF, 0.601, (1.5168, 64.2)),
    (INF, 1.5865, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 1.6941217e-03, -1.1376016e-03, -2.4962918e-04, 3.8312353e-05, 4.0542793e-05, 1.1841171e-05, -1.1532597e-05, -5.083079e-06),
    7: (-1.0, -1.9612267e-03, -1.1052671e-03, -2.1948131e-04, 9.5591962e-06, 3.5278132e-06, -5.488769e-05, 1.7736173e-05, -2.7498392e-06),
    8: (-4.1504, -6.6185586e-04, 1.8843873e-03, -7.1673398e-06, -2.8963858e-05, -1.1381264e-05, -2.5373697e-06, -4.1482322e-06, 1.3098283e-06),
    9: (-6.247, -2.8983549e-03, -9.4299547e-05, 3.5326308e-05, 1.2336303e-04, 1.800056e-05, 4.3119181e-06, 0.0, 0.0),
    10: (-1.0, -2.4626533e-03, -3.1516622e-04, -3.1025268e-05, 2.1468379e-06, 1.4923555e-05, 1.5811113e-05, 0.0, 0.0),
    11: (-1.0, 1.8662833e-03, 2.440765e-04, -2.5033399e-05, -2.8849868e-05, 1.3356898e-05, 2.1833442e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670192B2/example-13")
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
