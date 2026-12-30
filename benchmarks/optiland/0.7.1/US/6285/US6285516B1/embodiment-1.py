"""Camera lens, 6 elements, 7.95 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0028795, -0.003481394, 0.0001482759, -6.354846e-05, 3.554606e-06),
    2: (-0.5068076, -5.366969e-06, 0.0004633233, -0.0001581623, 1.310622e-05),
    6: (-1.0995583, 0.002504798, 0.0009335844, -0.000141418, 2.781313e-06),
    7: (-0.5982787, 0.003480994, 0.0003135343, 3.232037e-05, -7.154822e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.4864, 0.5, 1.64769),  # 1
    (4.0938, 0.3517, None),
    (6.1789, 1.87989, 1.83481),
    (-4.9052, 0.6, None),
    (INF, 2.42869, None),  # 5
    (-5.5, 1.31871, 1.8061),
    (-3.7203, 0.50022, None),
    (-4.4947, 0.5, 1.84666),
    (14.491, 0.22442, None),
    (28.5709, 3.01767, 1.83481),  # 10
    (-5.3613, 4.80471, None),
    (INF, 1.78, 1.5168),
    (INF, -0.04286099, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285516B1/embodiment-1")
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
