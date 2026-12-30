"""Night vision objective, 60 degrees, F/1.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.72127  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 7.8253e-06, -1.11153e-08, 2.15123e-10, -2.38797e-13),
    5: (0.0, 5.67052e-05, 1.78798e-07, 6.8483e-10, 3.50347e-11),
    10: (0.0, -2.902e-06, -1.79986e-08, 7.54531e-10, -2.98986e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-21.8065, 2.3682, 1.687598),  # 1
    (-20.5702, 0.1, None),
    (27.9826, 2.2703, 1.725042),
    (54.9, 1.3072, 1.715941),
    (74.37654, 1.0171, None),  # 5
    (INF, 0.9206, None),
    (-41.4933, 1.3, 1.727984),
    (20.8195, 6.3, 1.778378),
    (-25.5478, 0.1, None),
    (118.3377, 8.3371, 1.712596),  # 10
    (-19.6293, 0.1, None),
    (-63.579, 2.1617, 1.72724),
    (16.2292, 6.3956, 1.712596),
    (438.3341, 3.9222, None),
    (-12.5848, 1.3, 1.662425),  # 15
    (-384.9873, 0.6, None),
    (INF, 4.5, 1.483772),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5508846A/embodiment-1")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
