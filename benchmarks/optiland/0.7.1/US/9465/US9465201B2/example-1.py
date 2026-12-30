"""Camera lens, 6 elements, 10.313 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (1.6870566, -0.00028074117, 0.00096420819, -0.00017208994, -0.0034717313, 0.0039182835, -0.0018684657, 0.00042031828, -3.6955448e-05),
    4: (7.3206341, -0.0022850769, 0.0039573335, 0.0010374983, -0.0045621582, 0.0037234373, -0.0014197649, 0.00026482129, -1.9068712e-05),
    8: (-11.0, -0.0055467889, 0.0080825319, -0.0032481687, -0.00028146906, 0.0012791656, -0.00069463643, 0.00016518466, -1.5622223e-05),
    9: (-9.9894811, -0.0026395157, -0.00068791095, -0.00076347843, -0.00074918278, 0.0011367071, -0.00053862084, 0.00011554862, -9.7730725e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.7773, 1.72, 1.5168),  # 1
    (4.5935, 1.82, None),
    (6.1326, 2.51, 1.59201),
    (-18.128, 0.22, None),
    (INF, 1.93, None),  # 5
    (-18.2093, 0.75, 1.68893),
    (5.7297, 1.11, None),
    (39.9275, 2.95, 1.59201),
    (-7.1612, 0.18, None),
    (7.7689, 2.44, 1.883),  # 10
    (-73.3837, 1.03, None),
    (-8.0982, 0.88, 1.80518),
    (INF, 3.7, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US9465201B2/example-1")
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
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
