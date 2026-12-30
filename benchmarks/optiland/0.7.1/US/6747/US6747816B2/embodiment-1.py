"""Camera lens, 4 elements, 1 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.00056, 0.42858, -0.67453, 1.8195, -1.2588),
    4: (0.00456, 0.51631, -1.098, 3.5182, -2.9146),
    7: (0.00038, -0.47005, 4.841, -2.0694, -6.8707),
    8: (-0.28435, 0.37555, 1.4637, -3.6114, 16.012),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.891, 0.1566, 1.49583),  # 1
    (1.0823, 0.3564, None),
    (3.2472, 0.6713, 1.7433),
    (-1.3549, 0.6943, None),
    (-2.0177, 0.1343, 1.9229),  # 5
    (-26.4449, 0.0336, None),
    (9.5207, 0.7381, 1.497),
    (-0.5805, 1.074, None),
    (INF, 0.2909, 1.5168),
    (INF, 1e-05, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747816B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
