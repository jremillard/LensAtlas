"""Camera lens, 4 elements, 4.45 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-0.2372852363, -0.001563829503, 0.0003306908776, 4.775687503e-05, -8.46365005e-05, -0.0002470406364, 0.0001768512451, -4.650552882e-05, 5.049345263e-06),
    4: (-9.459570665, -0.0007271304498, -0.0001577353603, 6.019356252e-05, -0.0001140324157, -0.0003929747709, 0.000409514392, -0.0001388244978, 1.720315122e-05),
    6: (9.82509304, 0.005194942803, 0.007125711249, -0.002679007219, -0.002504929729, 0.0008995574922, 0.0008431652383, -0.0001946755346, -4.059294027e-05),
    7: (-3.353135326, 0.002793732674, -0.003362440363, -0.0004412792343, 5.948450816e-05, -0.002173695839, -0.0005497531937, 0.002880556679, -0.0009375716025),
    8: (-5.839799381, 0.00357898007, 0.0004725725769, 0.005274918238, 0.0003327238916, -0.00437300283, -0.003729281898, 0.005690804746, -0.001527172931),
    9: (-17.30677901, 0.001553762875, 0.0008034712604, -0.001928875144, 0.004028464452, 0.0004827012816, -0.004477605276, 0.002837369754, -0.0005276891998),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-19.1813, 0.9, 1.58913),  # 1
    (5.5902, 6.271, None),
    (6.6214, 3.0, 1.69098),
    (-4.6569, 0.704, None),
    (INF, 0.482, None),  # 5
    (-19.6807, 0.701, 1.614),
    (2.1692, 0.4, None),
    (2.8066, 2.0, 1.53391),
    (-10.0261, 4.088, None),
    (INF, 0.4, 1.5168),  # 10
    (INF, 0.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8508862B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
