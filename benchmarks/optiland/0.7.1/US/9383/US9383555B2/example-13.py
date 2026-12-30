"""Camera lens, 6 elements, 4.64 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0028737164, -0.001813535, 0.00065475083, -0.00067213841, -0.00010170421, 5.84314e-05, 4.3849473e-08, 3.9526003e-06),
    7: (-1.0, 0.002792064, -0.0017457556, -0.0031385275, 0.00066751302, 0.00038456395, -0.00015544188, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 0.0020403883, -0.0058328022, 0.00072045578, -0.0001448812, -3.103593e-05, 5.1926396e-05, 1.8758081e-05, -6.8379671e-06),
    10: (-1.0, 0.0010817327, 0.0033856758, -1.9121692e-05, -0.00025047474, -6.4197725e-05, 3.5909333e-05, 0.0, 0.0),
    11: (-1.0, -0.0028442848, 0.0091241463, 0.0013037685, -0.0021372721, -0.00091333892, 0.00036108992, 0.0, 0.0),
    12: (-1.0, -0.014577508, 0.016448269, -0.0053711862, -0.0015509112, -0.00016848553, 0.00017698934, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-20.034, 1.00005, 1.5168),  # 1
    (3.1433, 1.7401, None),
    (8.7797, 3.7, 1.804),
    (-5.3977, 2e-05, None),
    (INF, 0.70002, None),  # 5
    (-5.1254, 0.7, 1.614),
    (6.3925, 0.15, None),
    (3.9735, 2.48985, 1.511),
    (-3.9427, 0.2, None),
    (50.4014, 1.80007, 1.511),  # 10
    (-12.8445, 0.6, None),
    (-10.381, 0.70002, 1.614),
    (-300.021, 2.9, None),
    (INF, 1.0, 1.5168),
    (INF, 0.12603, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9383555B2/example-13")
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
