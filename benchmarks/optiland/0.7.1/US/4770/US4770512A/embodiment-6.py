"""Camera lens, 11 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 9.1718e-07, 1.2071e-10, 5.6621e-15, 1.6151e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (236.3516, 10.7087, 1.6583),  # 1
    (96.0618, 44.6414, None),
    (1481.0757, 21.4279, 1.60311),
    (-294.331, 11.0711, None),
    (295.2622, 13.571, 1.80518),  # 5
    (-1769.0704, 3.5713, None),
    (-612.1743, 5.8927, 1.66998),
    (97.1792, 27.5423, None),
    (92.9771, 26.2492, 1.816),
    (-255.1264, 0.5532, None),  # 10
    (-1723.6643, 5.4713, 1.58904),
    (126.1655, 14.0024, None),
    (INF, 18.8208, None),
    (-75.8547, 7.8569, 1.50137),
    (-160.7198, 1.0714, 1.49216),  # 15
    (-101.9118, 8.214, None),
    (-82.697, 5.357, 1.84666),
    (254.9063, 27.142, 1.7725),
    (-89.1108, 0.3571, None),
    (3033.6362, 17.8566, 1.816),  # 20
    (-125.5618, 134.281335, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4770512A/embodiment-6")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_I"] = focal_length(build(ROWS[0:4], first=1))
out["f_In"] = focal_length(build(ROWS[0:2], first=1))
out["f_IIp"] = focal_length(build(ROWS[8:10], first=9))
print(json.dumps(out))
