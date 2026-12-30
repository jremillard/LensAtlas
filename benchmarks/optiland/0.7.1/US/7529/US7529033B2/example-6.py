"""Projection lens, 16 elements, focal length 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.003136, 0.0027864, -0.00029486, -7.6745e-05, 1.8707e-05, -9.9307e-07, -7.2267e-08, 7.9574e-09, -3.7207e-11, -9.3699e-12),
    2: (-3.7978, 0.0038604, 0.0019327, -0.00039889, 2.3207e-05, 1.7131e-07, -7.3029e-07, 1.1252e-07, 4.1783e-09, -1.5325e-09, 6.6826e-11),
    3: (0.0, 0.0, 0.00099258, -1.699e-05, -6.372e-06, -2.0749e-07, -2.3344e-08, 5.8675e-09, 1.3467e-09, -6.3125e-12, -7.8494e-12),
    4: (0.0, 0.0, 0.0016247, -7.927e-05, -9.1718e-06, 3.3653e-07, 6.5887e-07, -5.7725e-08, 3.1191e-09, -4.31e-10, -1.1033e-11),
    20: (0.0, 0.0, 0.0034336, -0.0023125, 0.0008145, 0.00081957, -0.00075724, 0.00020872, -1.5193e-05, 0.0, 0.0),
    21: (0.0, 0.0, 0.0046538, -0.0050003, 0.0049602, -0.0023705, 0.00039652, 6.2337e-05, -2.5079e-05, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-15.1039, 1.2198, 1.491),  # 1
    (85.5906, 0.8451, None),
    (-79.8216, 1.0422, 1.491),
    (19.0678, 2.0412, None),
    (26.9718, 0.5037, 1.7725),  # 5
    (4.8343, 2.6876, None),
    (-13.8067, 0.4186, 1.6516),
    (4.9627, 3.7483, 1.71736),
    (-4.9627, 0.3908, 1.84666),
    (175.7698, 15.5071, None),  # 10
    (11.7014, 0.8486, 1.84666),
    (45.5942, 2.6054, None),
    (INF, 2.8087, None),
    (-6.0977, 0.2084, 1.804),
    (-93.7189, 0.0602, None),  # 15
    (4.2878, 1.4627, 1.62588),
    (-3.7012, 0.2084, 1.804),
    (3.9304, 1.5719, 1.497),
    (-3.9304, 0.0521, None),
    (-7.2098, 0.469, 1.51007),  # 20
    (-12.3295, 0.0532, None),
    (8.1741, 1.7478, 1.497),
    (-2.8475, 0.2258, 1.804),
    (4.8476, 1.4281, 1.48749),
    (-8.9835, 0.0521, None),  # 25
    (10.2377, 1.7093, 1.497),
    (-5.1518, 3.8803, None),
    (INF, 6.9999, 1.5168),
    (INF, 0.01116409, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529033B2/example-6")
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
