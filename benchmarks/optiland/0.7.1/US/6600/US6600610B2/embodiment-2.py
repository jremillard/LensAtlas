"""Camera lens, 5 elements, 100 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.415708, -7.39e-07, -3.7838e-10, 4.5827e-15, 1.0215e-19),
    7: (0.079976, 2.037e-06, -4.3914e-10, -4.2004e-15, 7.4006e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (105.6816, 2.6227, 1.51823),  # 1
    (35.2893, 6.854, None),
    (33.0082, 10.2677, 1.49023),
    (177.6108, 24.9938, None),
    (INF, 13.1133, None),  # 5
    (-24.824, 3.9654, 1.58364),
    (-1574.545, 0.1133, None),
    (463.4045, 10.2393, 1.7725),
    (-31.6661, 0.4616, None),
    (41.3116, 7.0812, 1.713),  # 10
    (38.309, 91.412038, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6600610B2/embodiment-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
