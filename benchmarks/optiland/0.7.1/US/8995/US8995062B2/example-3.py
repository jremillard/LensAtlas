"""Compact projection lens f/1.61, 21 mm. Optiland 0.7.1.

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
DISTANCE = 1581.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (1.988726, -5.2176515e-05, 4.676203e-08, 3.3210721e-10, -1.3580064e-10, 1.1674497e-12, -5.0372652e-15),
    12: (0.0, 7.2446e-06, 6.633185e-07, -2.6198413e-09, -9.2207049e-11, 9.1436803e-13, -5.9069863e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.92829, 4.24386, 1.8348),  # 1
    (60.21584, 2.929387, None),
    (40.40174, 1.5, 1.48749),
    (7.474034, 5.820551, None),
    (INF, 2.494573, None),  # 5
    (-9.536645, 1.416593, 1.84665),
    (17.77457, 6.397807, 1.8348),
    (-14.68224, 0.524664, None),
    (29.49231, 6.843086, 1.8348),
    (-31.83892, 0.349776, None),  # 10
    (20.28873, 2.098468, 1.53116),
    (15.9781, 3.304574, None),
    (INF, 17.5, 1.5168),
    (INF, 1.0, None),
    (16.76973, 3.63, 1.58913),  # 15
    (41.12506, 1.4, None),
    (INF, 0.7, 1.51633),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8995062B2/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
