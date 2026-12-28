"""US7227698B2/example-1: zoom lens, 17 elements, 37.74 mm, f/5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 37.74 / 5.2

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    10: (0.0, -0.00010197203, -5.9864948e-06, 6.3239314e-07, -2.2955553e-08),
    16: (0.0, -9.0047005e-05, 1.0298751e-06, -6.7772055e-08, 2.0176346e-09),
    28: (0.0, -1.5307901e-05, -1.6093656e-05, 5.0352433e-07, -1.1138404e-08),
    29: (0.0, 0.00019494141, -1.2810081e-05, 1.8629352e-07, -3.8610777e-09),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.419, 0.8, (1.92286, 20.88)),  # 1
    (19.667, 2.15, None),
    (INF, 12.349, (1.883, 40.79)),
    (INF, 0.1, None),
    (30.532, 2.016, (1.58913, 61.25)),  # 5
    (-40.926, 0.1, None),
    (16.808, 1.757, (1.497, 81.61)),
    (99.776, 9.81, None),
    (-124.542, 0.8, (1.7725, 49.77)),
    (7.058, 2.378, None),  # 10
    (-9.524, 1.038, (1.72916, 54.67)),
    (12.65, 0.01, (1.514, 42.83)),
    (12.65, 1.476, (1.92286, 20.88)),
    (-48.404, 0.984, None),
    (INF, 0.5, None),  # 15: stop
    (11.975, 4.379, (1.6935, 53.39)),
    (-10.341, 0.01, (1.514, 42.83)),
    (-10.341, 0.7, (1.80518, 25.46)),
    (-43.772, 9.841, None),
    (18.39, 0.7, (1.883, 40.79)),  # 20
    (10.262, 0.01, (1.514, 42.83)),
    (10.262, 2.935, (1.58144, 40.89)),
    (-23.748, 0.903, None),
    (-9.495, 1.271, (1.8061, 33.27)),
    (-55.61, 0.432, None),  # 25
    (26.936, 2.227, (1.497, 81.61)),
    (-19.736, 29.913, None),
    (19.346, 4.0, (1.53048, 55.72)),
    (-16.159, 0.27, None),
    (-200, 0.893, (1.84666, 23.78)),  # 30
    (18.29, 6.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.0002, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7227698B2/example-1")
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
