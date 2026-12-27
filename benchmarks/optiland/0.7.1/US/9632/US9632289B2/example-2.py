"""US9632289B2/example-2: camera lens, 14 elements, 51.53 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 51.53 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (325.1151, 1.26, (1.84666, 23.78)),  # 1
    (25.005, 4.86, (1.59522, 67.74)),
    (-65.8502, 0.1, None),
    (23.7023, 3.94, (1.7433, 49.33)),
    (-477.1992, 1.6, None),  # 5
    (-110.0872, 1.1, (1.73077, 40.5)),
    (19.2308, 2.51, None),
    (-48.4057, 1.09, (1.5168, 64.2)),
    (22.785, 2.29, (1.84666, 23.78)),
    (55.8224, 9.06, None),  # 10
    (67.2447, 2.95, (1.92286, 20.88)),
    (-67.2447, 2.67, None),
    (INF, 12.78, None),  # 13: stop
    (-32.909, 1.01, (1.74077, 27.79)),
    (32.909, 4.42, (1.59522, 67.74)),  # 15
    (-28.5899, 0.1, None),
    (68.8855, 3.07, (1.618, 63.33)),
    (-68.8855, 1.53, None),
    (37.2563, 3.05, (1.72916, 54.68)),
    (-869.7814, 1.84, None),  # 20
    (-119.8966, 1.0, (1.69895, 30.13)),
    (24.2116, 2.74, None),
    (-51.5043, 1.2, (1.51742, 52.43)),
    (INF, 1.5, None),
    (285.7313, 2.7, (1.67003, 47.23)),  # 25
    (-67.2064, 1.0, None),
    (INF, 1.22, (1.5168, 64.2)),
    (INF, 22.82, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A15
    4: (0.0, -1.9550665e-05, -6.8722473e-07, -3.4216443e-07, -2.0714687e-08, -7.9133616e-10, 7.4199724e-11, 1.6404159e-11, 1.4930815e-12, 1.1480296e-13, -1.4297347e-14, -3.1613586e-15, -1.9504977e-16, 3.5708148e-17),
    6: (0.0, 0.0, 3.8721613e-05, 0.0, -5.6798317e-07, 0.0, 4.3724886e-09, 0.0, -1.60159e-11, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -2.1695965e-05, 3.7014713e-05, -5.305559e-07, -2.7047951e-07, -2.9885209e-08, -8.6843351e-10, 7.1600167e-11, 6.3709072e-11, 6.4510163e-12, -3.0394797e-13, -9.3751903e-14, -1.3885646e-14, 1.7160695e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9632289B2/example-2")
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
