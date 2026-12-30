"""Small wide-angle projection lens f/2.8, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.051  # no value depends on it
DISTANCE = 467.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.0527, 0.11219, -0.03853, 0.0076289, 5.1083e-05, -0.00047277, 0.00011072, -7.5456e-06),
    2: (-14.7194, 0.35996, -0.20618, 0.26867, -0.15763, -0.0014009, 0.056362, -0.018603),
    6: (-39.3139, 0.0058884, 0.0074942, -0.00011417, 0.0022185, -0.001626, 0.00089247, -0.00015336),
    7: (-2.6316, -0.00897, -0.00060808, 0.0028704, -0.00075844, 0.001635, -0.00068646, 0.00012246),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.4646, 0.514, 1.5351),  # 1
    (11.1734, 0.6292, None),
    (INF, 1.9948, 1.5168),
    (INF, 0.0752, None),
    (INF, 1.2635, None),  # 5
    (4.3484, 1.4499, 1.5351),
    (-2.128, 0.0921, None),
    (-240.4137, 0.5721, 1.6385),
    (-3.4338, 2.493, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568714B2/embodiment-5")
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
