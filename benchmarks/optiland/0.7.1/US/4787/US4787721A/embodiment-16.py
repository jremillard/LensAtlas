"""Camera lens, 6 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.1318e-06, 5.617e-10, -6.0141e-14, -1.1459e-16, -1.5091e-19),
    11: (0.0, 5.9048e-07, 7.9552e-10, 1.069e-11, -2.2656e-14, 2.2174e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.93, 9.67, 1.7725),  # 1
    (83.336, 7.27, None),
    (-105.855, 4.46, 1.75),
    (185.128, 7.96, None),
    (69.504, 10.98, 1.6968),  # 5
    (-692.592, 0.43, None),
    (3585.642, 4.98, 1.4914),
    (-130.225, 12.54, None),
    (549.529, 6.04, 1.67003),
    (-116.02, 10.06, None),  # 10
    (-29.334, 4.51, 1.4914),
    (-252.94, 35.97114, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-16")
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
