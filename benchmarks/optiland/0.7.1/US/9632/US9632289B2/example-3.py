"""US9632289B2/example-3: camera lens, 14 elements, 51.5 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 51.5 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (1518.1285, 1.26, (1.84666, 23.78)),  # 1
    (26.3136, 6.5, (1.59522, 67.74)),
    (-53.5481, 0.1, None),
    (24.7803, 3.94, (1.7433, 49.33)),
    (-524.5779, 1.6, None),  # 5
    (-84.4894, 1.1, (1.73077, 40.5)),
    (19.9998, 2.44, None),
    (-42.9989, 0.94, (1.5168, 64.2)),
    (26.1261, 2.45, (1.84666, 23.78)),
    (103.2064, 9.0, None),  # 10
    (76.4558, 2.76, (1.92286, 20.88)),
    (-58.6881, 2.87, None),
    (INF, 11.65, None),  # 13: stop
    (-27.9922, 0.96, (1.74077, 27.79)),
    (29.1623, 4.17, (1.59522, 67.74)),  # 15
    (-27.084, 0.1, None),
    (105.8903, 2.45, (1.618, 63.33)),
    (-50.4769, 1.71, None),
    (38.6341, 2.62, (1.72916, 54.68)),
    (-180.7987, 1.85, None),  # 20
    (-113.0444, 1.0, (1.69895, 30.13)),
    (25.3257, 2.4, None),
    (-38.0511, 1.6, (1.51742, 52.43)),
    (-461.91, 1.97, None),
    (-702.6803, 2.65, (1.66998, 39.27)),  # 25
    (-52.4791, 1.0, None),
    (INF, 1.22, (1.5168, 64.2)),
    (INF, 23.31, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A15
    4: (0.0, -3.3491056e-05, 4.793004e-06, -8.2992155e-07, -3.7963534e-08, 1.1229057e-09, 2.9961967e-10, 2.4165618e-11, 7.1585654e-13, -1.0138865e-13, -1.967497e-14, -1.7542751e-15, -3.348833e-17, 1.9512417e-17),
    6: (0.0, 0.0, 2.4332599e-05, 0.0, -2.8442128e-07, 0.0, 1.031013e-09, 0.0, 1.4221749e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -3.7312248e-05, 3.1148247e-05, -2.1847994e-06, -1.6142985e-07, -4.4062531e-09, 1.2050734e-09, 4.5607771e-11, -1.0542759e-11, -5.3430955e-13, -2.3280524e-14, 1.8968486e-14, 1.7508796e-15, -2.280439e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9632289B2/example-3")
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
