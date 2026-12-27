"""US9201224B2/embodiment-5: camera lens, 8 elements, 19.7 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 19.7 / 2.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (130.02, 5.0, (1.8348, 42.7)),  # 1: stop
    (INF, 0.1, None),
    (46.528, 2.67, (1.6188, 63.9)),
    (24.644, 7.86, None),
    (-90.491, 2.0, (1.6477, 33.8)),  # 5
    (20.529, 10.56, None),
    (34.332, 3.0, (1.9229, 20.9)),
    (57.833, 26.59, None),
    (22.343, 5.35, (1.5928, 68.6)),
    (92.54, 0.1, None),  # 10
    (22.343, 5.35, (1.5928, 68.6)),
    (92.54, 6.25, None),
    (-40.887, 1.39, (1.8211, 24.1)),
    (38.392, 2.72, None),
    (80.099, 2.66, (1.6385, 55.4)),  # 15
    (-23.408, 27.41, None),
    (INF, 1.0, (1.5168, 64.2)),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -3.0148e-06, -5.9857e-10, -6.9641e-11, 1.9627e-13, -5.279e-16),
    14: (0.0, 6.0332e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201224B2/embodiment-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
