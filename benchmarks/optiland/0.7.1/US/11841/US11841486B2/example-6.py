"""US11841486B2/example-6: camera lens, 13 elements, 48.498 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 48.498 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (-247.95976, 2.8, (1.77791, 26.1)),  # 1
    (75.89689, 11.01, None),
    (114.39503, 7.0, (1.92286, 18.9)),
    (-837.42367, 0.1, None),
    (69.26549, 11.0, (1.58525, 61.72)),  # 5
    (196.03197, 0.1, None),
    (84.81564, 7.038, (1.53775, 74.7)),
    (1034.21503, 0.1, None),
    (91.91092, 5.0, (1.53775, 74.7)),
    (177.41757, 0.1, None),  # 10
    (33.30279, 12.0, (1.883, 39.22)),
    (-424.49645, 1.51, (1.72186, 28.91)),
    (61.07419, 1.5, None),
    (98.63832, 1.5, (1.91717, 19.14)),
    (21.0813, 7.0, None),  # 15
    (INF, 10.1, None),  # 16: stop
    (-22.42941, 1.1, (1.5878, 39.22)),
    (23.14403, 7.4, (1.883, 39.22)),
    (-31.61388, 1.0, None),
    (-33.94641, 1.8, (1.61724, 36.28)),  # 20
    (173.48601, 0.1, None),
    (47.71113, 7.271, (1.81834, 46.17)),
    (-26.72012, 1.21, (1.69584, 30.3)),
    (-56.34422, 14.4, None),
    (INF, 2.85, (1.5168, 64.2)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    20: (0.0, -2.3773046e-05, 5.6674484e-06, 5.6970844e-08, -1.9176909e-07, 1.9626233e-08, 2.9049337e-09, -6.6057808e-10, -1.9889473e-11, 1.0577029e-11, 7.5098137e-15, -9.7929627e-14, 7.5328476e-16, 5.339813e-16, -4.299277e-18, -1.5949215e-18, 7.7287369e-21, 2.0144963e-21),
    21: (0.0, 3.0929722e-06, 4.8487684e-06, -5.045691e-07, 1.525801e-08, 6.7914018e-09, -1.552488e-09, -1.1339723e-11, 2.411589e-11, -4.6114184e-13, -1.866018e-13, 3.8327989e-15, 7.9224149e-16, -7.760186e-18, -1.7504256e-18, -2.1972718e-20, 1.5807498e-21, 7.7734912e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
