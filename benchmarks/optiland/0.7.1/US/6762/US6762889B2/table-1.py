"""Short telephoto relay lens for a grating scale position sensor, 9x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2  # not given in the patent
EPD = 0.086  # no value depends on it
DISTANCE = 16.995  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (-0.542929, 4.4947e-06, 4.49161e-08),
    3: (-0.542929, -4.4947e-06, -4.49161e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.2, 1.597),  # 1
    (-10.9777919269, 0.805, None),
    (10.9777919269, 2.2, 1.597),
    (INF, 13.25, None),
    (-5.540166205, 2.0, 1.51),  # 5
    (5.540166205, 3.38, None),
    (-5.540166205, 2.0, 1.51),
    (5.540166205, 11.839, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6762889B2/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
