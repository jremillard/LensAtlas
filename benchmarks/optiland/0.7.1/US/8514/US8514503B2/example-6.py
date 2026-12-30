"""Miniature camera lens, 4 elements, 4.383 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-1.2085225, -0.007319952, 0.03272804, -0.08044216, -0.003787864, 0.1413319, -0.1236396, -0.0504518, 0.04603768),
    3: (-96.0, -0.001412142, -0.2574476, 0.04702602, 0.01039521, 0.0451541, -0.03060046, 0.1296446, -0.1134529),
    4: (-49.159815, -0.02458837, -0.09792371, -0.1579467, 0.1260639, -0.002862985, 0.03914439, 0.1852697, -0.1649477),
    5: (-9.3223394, 0.03218396, -0.1179835, 0.1928889, -0.1390448, -0.03343169, 0.07110589, 0.08221902, -0.06631041),
    6: (-10.795354, 0.01986006, -0.05868542, 0.03923382, 0.06000063, -0.08202073, -0.01163952, 0.05168887, -0.02034274),
    7: (-41.066073, -0.2042852, 0.02252329, 0.08870748, -0.02429529, -0.01490658, 0.004488162, 0.007384765, -0.003027547),
    8: (-90.0, -0.1945381, -0.02728447, -0.007323193, 0.0194276, 0.01185787, -0.002367091, -0.001269841, -1.240377e-05),
    9: (-7.5586934, -0.1081213, 0.02652238, -0.02004358, 0.02346485, -0.01482366, 0.002113708, 0.001413156, -0.0004326147),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.1, None),  # 1
    (2.144, 0.811, 1.531),
    (77.158, 0.105, None),
    (4.65, 0.479, 1.614),
    (2.922, 0.861, None),  # 5
    (-25.222, 0.722, 1.531),
    (-2.171, 0.571, None),
    (-3122.258, 0.49, 1.51),
    (1.41, 0.7, None),
    (INF, 0.145, 1.516),  # 10
    (INF, 0.095, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8514503B2/example-6")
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
