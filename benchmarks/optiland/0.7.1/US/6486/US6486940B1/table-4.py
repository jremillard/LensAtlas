"""Lithography lens with a beam splitter and an aspheric mirror for 157 nm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.15763  # um
STOP = 28  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 71.0257  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    16: (0.0, 8.25386e-09, -1.36412e-13, -4.41072e-17, 2.29567e-20, -6.72654e-24, 1.13058e-27, -1.00992e-31, 3.72128e-36),
    25: (0.0, 1.82601e-09, 9.56998e-14, 6.16098e-18, -4.25832e-22, 8.51395e-26, -7.80032e-30, 4.75429e-34, -1.14164e-38),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 6.0, 1.5587),  # 1
    (INF, 5.9971, None),
    (INF, 17.8788, 1.5587),
    (-1637.51, 6.8555, None),
    (-601.0743, 19.353, 1.5587),  # 5
    (337.2385, 39.1414, None),
    (372.9672, 35.0514, 1.5587),
    (-444.4615, 17.576, None),
    (-238.7418, 33.508, 1.5587),
    (-374.7892, 1.5026, None),  # 10
    (271.2372, 41.9745, 1.5587),
    (-2141.5952, 85.7471, None),
    (INF, -64.0738, "mirror"),
    (-218.7966, -30.0, 1.5587),
    (-378.3046, -41.2869, None),  # 15
    (210.2231518757, -30.2428, 1.5587),
    (331.4015, -2.0021, None),
    (-473.092, -15.0066, 1.5587),
    (-138.9426, -25.4542, None),
    (INF, -91.9338, 1.5587),  # 20
    (INF, 91.9338, "mirror"),
    (INF, 1.7156, None),
    (INF, 6.0, 1.5587),
    (INF, 23.2891, None),
    (-366.97517046, -23.2891, "mirror"),  # 25
    (INF, -6.0, 1.5587),
    (INF, -1.7156, None),
    (INF, -91.9336, 1.5587),
    (INF, -68.0, 1.5587),
    (INF, -1.7156, None),  # 30
    (INF, -4.4503, 1.5587),
    (INF, -0.5, None),
    (-379.1353, -21.8077, 1.5587),
    (304.9678, -0.5, None),
    (-94.2814, -17.3319, 1.5587),  # 35
    (-162.6972, -1.08, None),
    (-115.8596, -20.5225, 1.5587),
    (-73.3964, -3.8075, None),
    (-92.235, -42.4471, 1.5587),
    (-218.2297, -1.1466, None),  # 40
    (-155.2317, -5.2755, 1.5587),
    (-656.3405, -1.0, None),
    (INF, -0.9, 1.5587),
    (INF, -2.3, None),  # 44
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6486940B1/table-4")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
