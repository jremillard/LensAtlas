"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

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
    5: (0.0, -1.2497e-06, -4.0336e-10, 6.2329e-13, -5.4717e-16, 7.5221e-20),
    9: (0.0, 1.0912e-06, -2.7931e-09, 1.3251e-11, -1.9052e-14, 1.7289e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (47.077, 11.58, 1.7425),  # 1
    (139.07, 5.23, None),
    (-115.337, 5.03, 1.75),
    (140.522, 6.64, None),
    (233.488, 4.53, 1.4914),  # 5
    (322.928, 3.52, None),
    (104.109, 9.86, 1.713),
    (-88.587, 34.03, None),
    (-29.342, 4.53, 1.4914),
    (-72.026, 28.3883, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-5")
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
