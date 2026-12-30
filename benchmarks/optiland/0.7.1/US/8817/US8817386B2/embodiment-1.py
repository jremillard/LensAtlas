"""Miniature camera lens, 4 elements, 3.91 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.82162, 0.301987, -0.189694, -0.108638, 0.33361, -0.282679, -0.457314, 0.173626),
    2: (1.0, -0.00712175, 0.0366098, -0.599575, 1.86575, -3.76555, 2.8306, -1.37294e-09),
    4: (0.0, 0.161443, -0.07217, 0.683675, -2.70255, 5.5866, -4.36921, -0.000714981),
    5: (-10.0, 0.258789, 0.0209294, 0.405638, -0.581867, 1.63902, -0.857245, 0.000123986),
    6: (-0.372766, -0.127306, -0.451498, 0.755067, 0.599779, -0.624047, 0.908742, -2.18203e-05),
    7: (-0.702416, -0.0543513, 0.0402235, -0.430012, 0.866152, -0.148049, -0.04986, -0.134079),
    8: (1.0, -0.115041, 0.0344071, 0.00755486, -0.00605383, 0.00122439, -8.50716e-05, 0.0),
    9: (-0.679071, -0.157283, 0.0640563, -0.0242831, 0.00633428, -0.000929182, 5.69282e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.22445, 0.495, 1.544),  # 1
    (-20.685, 0.007, None),
    (INF, 0.036, None),
    (-11.2966, 0.25, 1.64),
    (3.3371, 0.544, None),  # 5
    (-0.99569, 0.423, 1.544),
    (-0.91528, 0.804, None),
    (-50.0, 0.473, 1.535),
    (3.0376, 0.6, None),
    (INF, 0.2, 1.516),  # 10
    (INF, 0.428, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817386B2/embodiment-1")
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
