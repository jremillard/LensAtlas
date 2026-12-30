"""Camera lens, 6 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.8416e-06, 1.3159e-09, -2.2902e-12, 1.8248e-15, 1.3319e-19),
    9: (0.0, 8.3374e-07, -5.4094e-09, 3.2277e-11, -6.3518e-14, 7.9866e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (39.564, 13.58, 1.6583),  # 1
    (121.406, 5.03, None),
    (-121.221, 4.39, 1.75),
    (145.392, 6.44, None),
    (231.883, 4.43, 1.4914),  # 5
    (310.385, 3.03, None),
    (117.513, 8.6, 1.7725),
    (-93.44, 22.76, None),
    (-24.768, 4.03, 1.4914),
    (-30.193, 3.03, None),  # 10
    (-40.067, 4.54, 1.4914),
    (-92.256, 30.27749, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-4")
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
