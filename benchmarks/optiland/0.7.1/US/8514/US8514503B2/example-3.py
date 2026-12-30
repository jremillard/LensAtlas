"""Miniature camera lens, 4 elements, 4.916 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.83381396, -0.002559932, 0.03391533, -0.01260776, -0.03748904, 0.1014358, -0.08358396, 0.02628505, -0.009038488),
    3: (-100.0, -0.005256478, 0.002729686, 0.01908192, -0.09542736, 0.003355523, -0.04070832, 0.1235852, -0.07371302),
    4: (-0.81814305, -0.01545175, 0.04452476, -0.09676714, 0.07497131, -0.122716, -0.05643276, 0.1863406, -0.08451306),
    5: (-3.3437131, 0.03078224, -0.06382933, 0.2370066, -0.1634571, -0.07023053, 0.0604908, 0.09077329, -0.04787799),
    6: (-11.001819, -0.00946041, -0.03589711, 0.0119954, 0.03584961, -0.07710569, 0.004557435, 0.05896049, -0.03153702),
    7: (-51.000764, -0.1814967, 0.004101796, 0.06794501, -0.02960442, -0.0141404, 0.005930307, 0.007983866, -0.003199146),
    8: (-91.0, -0.1816483, -0.02773338, -0.009702487, 0.01712598, 0.01053806, -0.00284802, -0.001234266, 0.0002238042),
    9: (-10.465873, -0.09864052, 0.01691079, -0.02715556, 0.02624295, -0.0147509, 0.002047194, 0.001386765, -0.0004408889),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.13, None),  # 1
    (1.669, 0.807, 1.531),
    (56.301, 0.1, None),
    (8.065, 0.479, 1.614),
    (2.492, 0.905, None),  # 5
    (-9.433, 1.04, 1.531),
    (-2.932, 0.539, None),
    (-997.097, 0.494, 1.51),
    (2.311, 0.7, None),
    (INF, 0.145, 1.516),  # 10
    (INF, 0.077, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8514503B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
