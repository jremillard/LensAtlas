"""Wide projection lens with light entering at the stop, 28 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.92441, 3.59196e-06, -3.01941e-09, 2.66352e-12, 3.13873e-15, -4.65878e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (57.1109, 3.0, 1.4914),  # 1
    (25.9317, 22.66, None),
    (-104.936, 3.0, 1.76241),
    (55.2563, 13.62, None),
    (27917.5984, 9.99, 1.68878),  # 5
    (-99.7675, 27.26, None),
    (157.4126, 10.9, 1.49576),
    (-104.6019, 33.1, None),
    (95.0227, 7.03, 1.48847),
    (-957.8819, 1.11, None),  # 10
    (INF, 40.38, None),
    (420.0516, 4.94, 1.8335),
    (56.5979, 4.01, None),
    (138.5886, 8.49, 1.73521),
    (-103.2509, 14.31, None),  # 15
    (53.0391, 18.59, 1.4875),
    (-169.8101, 5.93, None),
    (INF, 42.0, 1.5168),
    (INF, 10.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6188524B1/example-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
