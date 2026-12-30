"""Wide-angle lens, 8 elements, 2.757 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.461678, -0.001973816, -0.001092328, 0.0001300557, -5.286833e-06, 2.903912e-20),
    4: (-0.76878, 0.003904268, -0.002233602, 0.0002748518, -1.757353e-05, 3.147059e-22),
    9: (6.197226, 0.004309783, 0.0007059398, 0.0001057363, -8.207393e-06, -3.81563e-22),
    10: (-47.876973, -0.005137853, 0.003275222, -0.0004620961, 9.393574e-05, -1.182229e-21),
    14: (-0.73631, -0.002797389, 0.0001474756, -7.219679e-06, -1.748435e-07, 5.586896e-20),
    15: (1.668835, 0.002458659, -6.260831e-05, -1.485496e-06, -2.451171e-07, 2.566115e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.698062, 0.6, 1.713),  # 1
    (3.149247, 1.805832, None),
    (4.729328, 0.5, 1.808),
    (2.12346, 1.511239, None),
    (29.4562, 1.39503, 1.911),  # 5
    (-4.267443, 0.5, 1.607),
    (-14.060062, 0.8, None),
    (INF, 0.6, None),
    (9.095274, 1.311782, 1.774),
    (-8.748841, 0.1, None),  # 10
    (17.619924, 1.758061, 1.593),
    (-3.03321, 0.5, 1.785),
    (13.527142, 0.989673, None),
    (4.848865, 2.128383, 1.497),
    (-13.188461, 0.3, None),  # 15
    (INF, 0.5, 1.517),
    (INF, 2.699818, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11829005B2/embodiment-2")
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
