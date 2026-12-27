"""US9753256B2/example-12: camera lens, 6 elements, 9.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 9.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.4616, 1.70006, (1.5891, 61.1)),  # 1
    (5.5765, 1.50002, None),
    (-1600.0989, 2.25002, (1.618, 63.3)),
    (-13.2059, 0.1, None),
    (5.5969, 2.50026, (1.8061, 40.9)),  # 5
    (14.1507, 0.84998, None),
    (INF, 0.2, None),  # 7: stop
    (893.9375, 0.84997, (1.9229, 18.9)),
    (5.3658, 0.80001, None),
    (-11.6782, 2.89999, (1.883, 40.8)),  # 10
    (-7.2508, 0.10001, None),
    (8.1201, 2.29998, (1.618, 63.3)),
    (-80.0, 5.0, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.35329, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    5: (-1.0, -2.2560817e-04, 2.275377e-03, -1.9585518e-03, 1.0995384e-03, -2.8829049e-04, 3.0696346e-05),
    6: (-1.0, 3.4855282e-03, -7.9891535e-03, 7.9992678e-03, -4.0367159e-03, 9.8125289e-04, -8.8533321e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-12")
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
