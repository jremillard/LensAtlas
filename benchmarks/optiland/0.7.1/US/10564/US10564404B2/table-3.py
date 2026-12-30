"""Camera lens, 9 elements, 0.72 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.036  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.05230175, -0.0129026, 0.002718709, -0.0004867408, 3.612638e-05),
    4: (0.01855, 0.02876307, 0.05488615, -0.06310769, 0.04486594, -0.01120746),
    7: (0.0, -0.02900078, 0.007151029, -0.0005049141, 0.0, 0.0),
    8: (0.0, 0.0006977398, 0.001542743, 0.000464498, 0.0, 0.0),
    16: (0.0, -0.03531898, 0.01572334, 0.02221693, 0.0, 0.0),
    17: (0.0, 0.03143398, -0.001590325, 0.06424623, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.77, 0.37, 1.835),  # 1
    (2.148, 1.27, None),
    (-14.453, 0.24, 1.74),
    (1.904, 1.25, None),
    (-2.613, 0.18, 1.593),  # 5
    (21.686, 0.16, None),
    (3.047, 0.84, 1.805),
    (-3.469, 0.42, None),
    (INF, 1.21, 2.001),
    (INF, 1.21, 2.001),  # 10
    (INF, 0.42, None),
    (INF, 0.08, None),
    (1.505, 0.49, 1.729),
    (-5.142, 0.11, 1.847),
    (1.524, 0.07, None),  # 15
    (1.951, 0.39, 1.689),
    (-3.628, 1.02, None),
    (INF, 0.16, 1.517),
    (INF, 0.16, None),
    (INF, 0.26, 1.517),  # 20
    (INF, 0.28, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564404B2/table-3")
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
