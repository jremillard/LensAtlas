"""Camera lens, 6 elements, 3.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.984959, -0.004207, 0.000373, -0.000353, 0.0),
    4: (18.400288, 0.002266, -0.00016, 0.0, 0.0),
    6: (5.680808, 0.015847, 0.001601, -0.000682, 0.000239),
    7: (0.140001, 0.006007, -0.000822, -2e-06, 0.0),
    10: (0.075623, 0.001234, -0.001957, 0.000277, -1.3e-05),
    11: (-0.961879, -0.023497, 0.006347, -0.000885, 4.8e-05),
    12: (-1.913323, -0.024659, 0.007334, -0.000952, 4.4e-05),
    13: (-11.54384, -0.002763, 5.4e-05, 8.4e-05, -1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.113, 0.4, 1.7725),  # 1
    (2.167, 0.908, None),
    (14.248, 0.851, 1.6612),
    (-17.422, 0.962, None),
    (INF, 0.225, None),  # 5
    (-4.909, 1.431, 1.5345),
    (-3.273, 0.1, None),
    (6.025, 1.574, 1.7433),
    (-7.126, 0.238, None),
    (-7.873, 0.625, 1.6428),  # 10
    (3.532, 0.1, None),
    (3.482, 1.876, 1.5345),
    (-6.445, 0.5, None),
    (INF, 0.4, 1.5168),
    (INF, 3.263, None),  # 15
    (INF, 0.4, 1.5168),
    (INF, 0.15, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11686920B2/table-1")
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
out["bf"] = focus(lens)
print(json.dumps(out))
