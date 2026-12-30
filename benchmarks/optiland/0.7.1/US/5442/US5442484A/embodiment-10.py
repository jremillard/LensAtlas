"""Projection television lens with gap for a mirror, 41.01 mm F/4.5, embodiment 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (102.52516, 3.43121e-08, 7.65024e-11, 1.05031e-14, 9.24494e-18),
    16: (-2000.0, 4.05307e-07, 5.41539e-11, 4.52024e-14, 5.34341e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (214.09482, 18.0, 1.6968),  # 1
    (910.9298, 0.1, None),
    (193.62553, 5.0, 1.61293),
    (56.62424, 21.52, None),
    (358.74711, 4.0, 1.63854),  # 5
    (68.54356, 95.0, None),
    (275.62302, 14.0, 1.69894),
    (-114.80012, 3.31, None),
    (INF, 60.7, None),
    (-56.84164, 4.34, 1.84666),  # 10
    (191.34903, 26.0, 1.6968),
    (-57.44741, 0.1, None),
    (122.68404, 23.0, 1.62299),
    (-141.10233, 0.1, None),
    (-509.36767, 3.0, 1.49154),  # 15
    (-1156.99893, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.38352, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-10")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
