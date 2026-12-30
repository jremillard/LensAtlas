"""Miniature camera lens, 4 elements, 0.9906 mm, f/2.2004. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.8631669, 0.6436758, -159.6018, 8206.267, -240902.9, 3815874.0, -30582150.0, 96519550.0, 0.0, 0.0),
    3: (116.3816, -5.315387, 239.7679, -9011.746, 230941.8, -5724754.0, 115079100.0, -1019396000.0, 0.0, 0.0),
    5: (-14.22326, -24.55783, 176.0403, 7924.923, -355675.2, 6763793.0, -57774390.0, 45156040.0, 3016566000.0, -17142710000.0),
    6: (-3.900128, -20.61046, 454.1373, -7925.713, 87426.15, -563775.7, 2305535.0, -6075618.0, -8395059.0, 133277700.0),
    7: (-388.716, -3.063321, 22.798, -160.5901, 402.4252, -1022.838, 11371.47, 50014.61, -1233233.0, 3972734.0),
    8: (-11.016, -4.563956, 37.98765, -253.8782, 1006.696, -2139.985, 1678.984, -713.2659, 5324.76, -4700.86),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (0.755560397, 0.22, 1.535),
    (-3.24140231, -0.012, None),
    (INF, 0.17, None),
    (-0.385118635, 0.269, 1.567),  # 5
    (-0.237712279, 0.027, None),
    (1.219426548, 0.141, 1.661),
    (0.363399746, 0.091, None),
    (INF, 0.145, 1.517),
    (INF, 0.395, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11550120B2/table-15")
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
