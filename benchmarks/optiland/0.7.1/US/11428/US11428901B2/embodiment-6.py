"""Folded mirror tele lens for a phone camera, 12.359 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.0021881, 0.00096145, -0.00052523, 0.00015944, -3.1114e-05, 3.9617e-06, -3.1093e-07, 1.3502e-08, -2.4743e-10),
    2: (0.0, -0.0042695, 0.0053701, -0.0022285, 0.00056058, -8.9061e-05, 9.0848e-06, -5.6653e-07, 1.9359e-08, -2.7986e-10),
    4: (0.0, -0.004703, 0.0087957, -0.0038302, 0.0010587, -0.00019436, 2.3843e-05, -1.8739e-06, 8.5087e-08, -1.7011e-09),
    5: (0.0, -0.00085027, 0.00083391, -0.00028657, 5.9657e-05, -8.2392e-06, 7.6141e-07, -4.5423e-08, 1.5738e-09, -2.4001e-11),
    6: (0.0, -0.004703, 0.0087957, -0.0038302, 0.0010587, -0.00019436, 2.3843e-05, -1.8739e-06, 8.5087e-08, -1.7011e-09),
    7: (0.0, -0.0042695, 0.0053701, -0.0022285, 0.00056058, -8.9061e-05, 9.0848e-06, -5.6653e-07, 1.9359e-08, -2.7986e-10),
    8: (0.0, -0.009271, 0.017012, -0.030586, 0.035186, -0.025992, 0.012246, -0.0035431, 0.00056984, -3.8488e-05),
    9: (0.0, -0.0042695, 0.0053701, -0.0022285, 0.00056058, -8.9061e-05, 9.0848e-06, -5.6653e-07, 1.9359e-08, -2.7986e-10),
    10: (0.0, 0.03304, -0.1344, 0.59317, -1.2446, 1.5393, -1.1614, 0.52635, -0.13167, 0.014003),
    11: (0.0, -0.02271, 0.022452, -0.0088455, -0.0032092, 0.0059378, -0.0032581, 0.00092485, -0.00013673, 8.3311e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.3295, 2.089, 1.5831),  # 1
    (-5.53735, -0.487, None),
    (INF, 0.878, None),
    (-4.26645, 0.769, 1.5831),
    (-9.2351, -0.769, "mirror"),  # 5
    (-4.26645, -0.39, None),
    (-5.53735, -1.779, 1.5831),
    (-5.66387, 1.779, "mirror"),
    (-5.53735, 1.261, None),
    (-1.52561, 1.0, 1.8211),  # 10
    (-3.08272, 0.3, None),
    (INF, 0.21, 1.5168),
    (INF, 0.34, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11428901B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f3"] = focal_length(build(ROWS[9:11], first=10))
out["IH"] = None  # this program cannot calculate it
print(json.dumps(out))
