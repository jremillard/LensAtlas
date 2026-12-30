"""Small wide-angle projection lens f/2.8, embodiment 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.081  # no value depends on it
DISTANCE = 467.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-7.0477, 0.10848, -0.038339, 0.0077327, 3.985e-05, -0.0004619, 0.00011639, -1.0413e-05),
    2: (-94.5295, 0.29025, -0.20858, 0.26705, -0.1621, -0.0032768, 0.049433, -0.014619),
    4: (-371.1687, -0.00076979, 0.0043541, -0.0023774, 0.0014695, -0.0017607, 0.00090937, -0.00022329),
    5: (-1.8237, -0.0073643, 0.00085003, 0.0025492, -0.0015015, 0.0010432, -0.0007988, 0.00017294),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.2163, 0.4836, 1.5351),  # 1
    (-3.8848, 2.47, None),
    (INF, 1.1751, None),
    (17.8461, 0.6024, 1.5351),
    (-2.6404, 0.1, None),  # 5
    (8.779, 1.7821, 1.6385),
    (-5.3074, 2.9945, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568714B2/embodiment-6")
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
