"""US9835833B2/example-1: wide-angle lens, 12 elements, 12.37 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 12.37 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.7143, 2.0, (1.754999, 52.32)),  # 1
    (15.1675, 9.0, None),
    (63.0656, 2.0, (1.517598, 63.5)),
    (14.3618, 5.12, None),
    (28.2767, 7.76, (1.804, 46.58)),  # 5
    (-15.6249, 1.5, (1.595509, 39.24)),
    (30.009, 0.2, None),
    (20.6158, 1.5, (1.592824, 68.63)),
    (10.0, 3.42, None),
    (22.4239, 5.51, (1.903658, 31.32)),  # 10
    (-10.0, 1.0, (1.740769, 27.79)),
    (42.5957, 1.75, None),
    (INF, 3.5, None),  # 13: stop
    (17.9605, 1.51, (1.60342, 38.03)),
    (11.3636, 7.0, (1.496999, 81.54)),  # 15
    (-17.0326, 3.04, None),
    (-8.3333, 2.04, (1.8061, 40.4)),
    (-10.3304, 1.5, None),
    (-65.0769, 1.51, (1.92286, 18.9)),
    (167.7408, 5.0, (1.496999, 81.54)),  # 20
    (-16.425, 11.81, None),
    (INF, 1.22, (1.516798, 64.2)),
    (INF, 1.002911, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-3.5397691, -4.638132e-05, 3.3758954e-05, -1.1105315e-05, 5.0004865e-06, -1.1781513e-06, 1.1151818e-07, 2.5850597e-09, -9.4537224e-10, -4.0621889e-11, 1.0300527e-11, 5.207632e-13, -1.2180825e-13, 8.9573145e-16, 4.9662513e-16, -9.9403738e-18, -1.1485039e-18, 3.8536898e-20, 1.1545287e-22),
    17: (-1.41108442, 3.0843868e-04, 2.3389895e-04, -1.0977775e-04, 6.7634935e-05, -1.6216965e-05, 1.2554669e-06, 6.6626637e-07, -2.951911e-07, 5.5324227e-08, -3.5952437e-09, -7.1462247e-10, 1.3976078e-10, 1.6183572e-11, -7.9557073e-12, 1.0191129e-12, -4.9743211e-14, -2.6958448e-16, 7.5049473e-17),
    18: (-1.16776985, 3.7793553e-04, 1.0836979e-04, 7.1960203e-05, -3.4384333e-06, -4.4562234e-06, 1.5763041e-06, -5.1157324e-08, -4.0918396e-08, 2.2537318e-09, 8.0047469e-10, -6.3400336e-11, -2.6957937e-12, -1.4910124e-13, -1.249881e-13, 4.2958881e-14, -2.3692605e-15, -1.5453271e-16, 1.2433694e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9835833B2/example-1")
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
