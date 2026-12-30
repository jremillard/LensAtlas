"""Camera lens, 4 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.444e-07, -8.2134e-09, 4.8225e-12, 5.9341e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.1336, 9.9707, 1.6935),  # 1
    (75.7176, 2.9326, None),
    (-155.5389, 2.9326, 1.7847),
    (41.2871, 4.1056, None),
    (55.105, 9.7947, 1.63636),  # 5
    (-71.0312, 15.6137, None),
    (-17.1978, 3.8123, 1.49216),
    (-25.1689, 50.28292, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659190A/embodiment-2")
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
out["f_123"] = None  # this program cannot calculate it
out["f_4"] = None  # this program cannot calculate it
print(json.dumps(out))
