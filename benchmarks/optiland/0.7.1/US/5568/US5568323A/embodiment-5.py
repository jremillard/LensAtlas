"""US5568323A/embodiment-5: camera lens, 14 elements, 29 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 29 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-0.10000000000000009, 2.9616e-06, 6.2403e-10, 1.5674e-12, -2.0023e-16),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (142.563, 2.0, (1.7725, 49.6)),  # 1
    (29.371, 9.9, None),
    (589.333, 2.0, (1.72916, 54.7)),
    (57.844, 0.55, None),
    (45.772, 5.12, (1.84666, 23.9)),  # 5
    (117.239, 45.91, None),
    (2292.096, 5.9, (1.7725, 49.6)),
    (-37.764, 1.5, (1.68893, 31.1)),
    (-170.564, 0.1, None),
    (37.431, 1.7, (1.80518, 25.4)),  # 10
    (24.023, 8.0, (1.48749, 70.2)),
    (114.789, 0.1, None),
    (44.002, 4.8, (1.7725, 49.6)),
    (292.417, 2.15, None),
    (INF, 1.52, None),  # 15: stop
    (-21691.817, 3.3, (1.84666, 23.9)),
    (-41.191, 1.5, (1.7432, 49.3)),
    (66.539, 3.0, None),
    (-37.044, 1.63, (1.8061, 40.9)),
    (-67.314, 15.54, None),  # 20
    (-180.116, 5.0, (1.5924, 68.3)),
    (-27.614, 0.1, None),
    (63.29, 5.0, (1.5924, 68.3)),
    (-92.026, 2.47, None),
    (-28.946, 1.5, (1.76182, 26.5)),  # 25
    (-111.878, 39.8614, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5568323A/embodiment-5")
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
