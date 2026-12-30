"""Miniature camera lens, 2 elements, 3.52 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-17.9453, 0.0063449, -0.005539, 3.1005e-06, 5.7561e-07),
    3: (-2.4734, -0.034053, -0.00016542, -5.2226e-07, -1.3722e-09),
    4: (-1.489, 0.01533, 7.4376e-05, 2.4721e-07, 6.9815e-10),
    5: (-1.6705, 0.03165, 0.00049449, 2.5647e-05, 3.1272e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (4.3883, 2.74817, 1.531029),
    (-1.4487, 1.05586, None),
    (-0.4913, 0.88726, 1.531029),
    (-0.6961, 0.0, None),  # 5
    (INF, 0.3, 1.516312),
    (INF, 1.00383, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6650485B2/embodiment-2")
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
