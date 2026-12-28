"""US4806003A/embodiment-2: camera lens, 10 elements, 100 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 100 / 1.45

ASPHERES = {  # surface: conic constant, A4, A6, A8
    17: (0.0, 2.9251e-07, 3.6733e-11, -4.6789e-15),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (239.866, 5.364, (1.6228, 56.98)),  # 1
    (81.017, 28.732, None),
    (-286.259, 5.634, (1.6172, 54)),
    (155.205, 9.859, None),
    (155.466, 18.31, (1.7885, 45.68)),  # 5
    (-380.593, 22.535, None),
    (177.527, 16.62, (1.7885, 45.68)),
    (-966.828, 0.563, None),
    (114.698, 28.169, (1.765, 46.25)),
    (-90.911, 5.635, (1.72342, 37.88)),  # 10
    (83.782, 11.68, None),
    (INF, 22.123, None),  # 12: stop
    (-57.194, 5.634, (1.7552, 27.51)),
    (238.447, 18.31, (1.72, 50.31)),
    (-97.321, 0.563, None),  # 15
    (-246.649, 9.859, (1.72, 50.31)),
    (-159.563, 0.563, None),
    (1154.173, 19.155, (1.72, 50.31)),
    (-97.584, 104.9734, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4806003A/embodiment-2")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
