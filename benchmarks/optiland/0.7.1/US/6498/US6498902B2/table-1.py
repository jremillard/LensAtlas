"""Display inside a viewfinder: prism with a correcting surface, relay lens and eyepiece, 19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, -0.00012, 0.0),
    13: (-1.0, 6.641e-05, 2.858e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 4.0, 1.49176),  # 1
    (INF, 4.0, None),
    (50.752, 5.0, 1.6968),
    (-21.4, 25.5, None),
    (-7.7, 5.8, 1.84666),  # 5
    (19.865, 6.3, 1.70154),
    (-13.25, 0.6, None),
    (57.346, 3.6, 1.7725),
    (-30.734, 42.7, None),
    (7.7, 4.2, 1.84666),  # 10
    (6.564, 15.35, None),
    (20.902, 6.0, 1.49176),
    (-9.896, 15.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6498902B2/table-1")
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
out["f"] = focal_length(build(ROWS[2:13], first=3))
print(json.dumps(out))
