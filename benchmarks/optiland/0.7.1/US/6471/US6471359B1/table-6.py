"""Wide projection lens for a flat television, 11.555 mm, field 79.6 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.58  # no value depends on it
DISTANCE = 540.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.708866, -5.62408e-07, 1.86508e-09, -6.74529e-13, 3.91593e-17),
    2: (-0.032907, -1.77723e-06, 1.36099e-09, 1.9346e-12, -1.94373e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (73.54647, 5.0, 1.492),  # 1
    (37.99018, 17.0, None),
    (INF, 6.665098, None),
    (157.39258, 5.0, 1.755199),
    (32.58464, 13.0, None),  # 5
    (-160.0, 5.0, 1.563839),
    (160.0, 5.0, None),
    (-133.5341, 13.0, 1.60342),
    (-29.38839, 4.0, 1.744002),
    (-105.37172, 11.0, None),  # 10
    (451.49177, 12.0, 1.60342),
    (-80.15704, 150.0, None),
    (INF, 26.066, None),
    (816.98841, 3.0, 1.716998),
    (24.30254, 10.0, 1.755199),  # 15
    (-164.10964, 8.813891, None),
    (103.71281, 10.0, 1.487489),
    (-29.27867, 2.2, 1.755198),
    (40.82757, 8.486305, 1.487489),
    (-114.8373, 0.1, None),  # 20
    (67.53347, 11.0, 1.60311),
    (-59.13659, 15.0, None),
    (INF, 1.0, 1.516798),
    (INF, 1.5, None),
    (INF, 28.8, 1.647689),  # 25
    (INF, 25.9, 1.846682),
    (INF, 0.7, 1.516798),
    (INF, 5.0, None),
    (INF, 1.1, 1.516798),
    (INF, 0.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6471359B1/table-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
