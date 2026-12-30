"""Miniature camera lens, 4 elements, 3.28 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.25364831, -0.07753118, 1.2291438, -7.8086978, 25.493056, -39.257511, 10.109932, 0.0),
    3: (549.10111, -0.077916259, 1.1580918, -8.0037672, -3.2910059, 48.825625, -53.320887, 0.0),
    4: (-177.4651, 0.36184422, 0.17638199, -3.3506962, -14.906025, 64.462794, -44.088031, 0.0),
    5: (56.802279, 0.94031723, -1.7346081, 4.1298659, 2.8621841, -40.818628, 89.829881, 0.0),
    6: (-3.8980496, -0.29718521, -0.051341042, -1.396285, -5.5220011, 10.09691, 42.807378, -93.219929),
    7: (-2.2456465, -0.15497952, -0.11631991, -0.82951567, 0.49274804, 1.0709023, 0.7497129, -1.5027177),
    8: (-565.71673, -0.5725547, 0.21662849, 0.047834559, -0.014041772, -0.0056061872, -0.00088286172, 0.00035631882),
    9: (-2.4328185, -0.52468297, 0.3556356, -0.17762108, 0.040696121, 0.00093405871, -0.0019104675, -3.8773448e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.15, None),  # 1
    (0.904212, 0.430212, 1.54),
    (15.379767, 0.049238, None),
    (-3.541585, 0.154405, 1.63),
    (5.81208, 0.649693, None),  # 5
    (-1.353189, 0.266346, 1.54),
    (-0.986605, 0.452364, None),
    (-6.699546, 0.305318, 1.53),
    (1.732706, 0.199933, None),
    (INF, 0.3, 1.52),  # 10
    (INF, 0.414, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9678310B2/table-5")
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
