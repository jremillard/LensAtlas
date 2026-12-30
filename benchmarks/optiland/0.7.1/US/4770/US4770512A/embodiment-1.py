"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -7.9764e-07, -9.3688e-11, -7.8646e-16, -3.2028e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (212.7228, 10.7345, 1.58921),  # 1
    (90.7741, 52.701, None),
    (984.8515, 18.6507, 1.58913),
    (-484.2667, 0.3661, None),
    (196.7089, 18.347, 1.80518),  # 5
    (-5584.2503, 11.1192, 1.58921),
    (72.3487, 34.6362, None),
    (105.89, 28.8438, 1.713),
    (-161.2411, 0.598, None),
    (-1131.6585, 5.0159, 1.58921),  # 10
    (153.2492, 12.0409, None),
    (INF, 15.4852, None),
    (-151.8295, 8.1081, 1.51742),
    (INF, 14.3342, None),
    (-101.5101, 5.2589, 1.84666),  # 15
    (250.1086, 26.7816, 1.816),
    (-82.7431, 0.3581, None),
    (921.0977, 14.2882, 1.816),
    (-184.3846, 132.142929, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4770512A/embodiment-1")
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
print(json.dumps(out))
