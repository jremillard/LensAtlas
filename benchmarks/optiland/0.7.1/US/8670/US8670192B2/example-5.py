"""US8670192B2/example-5: camera lens, 5 elements, 5.58 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.58 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-18.4755, 1.196, (1.58913, 61.1)),  # 1
    (3.4671, 1.7297, None),
    (5.9015, 3.486, (1.788, 47.4)),
    (-7.7213, 0.1108, None),
    (INF, 1.7633, None),  # 5: stop
    (-4.0673, 0.7, (1.63355, 23.6)),
    (5.6271, 0.15, None),
    (4.5276, 2.433, (1.51104, 56.8)),
    (-5.9265, 0.2, None),
    (5.2795, 1.4002, (1.51104, 56.8)),  # 10
    (85.0009, 4.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.1403, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 1.445316e-03, -5.0521608e-04, -5.2169114e-04, -1.1096814e-04, 1.2875847e-05, 1.7807387e-05, -4.4373849e-05, -1.0141562e-05),
    7: (-1.0, 4.9510916e-04, -9.1258248e-04, 1.1111402e-04, 1.6056681e-04, -1.1977188e-04, -2.2560934e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 5.4063636e-04, 3.7544397e-03, 3.1597391e-05, -4.9754543e-05, -1.670343e-05, 1.2669522e-06, -1.9229329e-05, 3.9583927e-06),
    9: (-6.247, -2.866544e-03, -1.508978e-03, -1.6419681e-04, 2.2237079e-04, -7.9565089e-06, 5.6816421e-05, 0.0, 0.0),
    10: (-1.0, -2.5309264e-03, 3.281071e-04, 5.6581513e-05, -2.2558428e-05, -1.7116414e-05, 3.759258e-06, 0.0, 0.0),
    11: (-1.0, 1.4593309e-03, 1.1815652e-04, 1.2299779e-04, -1.4591394e-05, -4.112406e-05, 1.7157576e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670192B2/example-5")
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
