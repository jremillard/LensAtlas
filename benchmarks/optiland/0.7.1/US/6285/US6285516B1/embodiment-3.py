"""Camera lens, 6 elements, 7.96 mm, f/2.8. Optiland 0.7.1.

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
    1: (1.002984, -0.00365257, 0.0002397569, -7.167973e-05, 3.974876e-06),
    2: (-0.5097605, -0.0004599566, 0.0005444733, -0.0001625769, 1.319103e-05),
    6: (-1.0921658, 1.621594e-05, 0.001008185, -0.0001258242, 1.483907e-06),
    7: (-0.5855829, 0.002267968, 0.0002679303, 3.484989e-05, -5.803231e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.374, 0.5, 1.64769),  # 1
    (4.1725, 0.30365, None),
    (6.0397, 1.86555, 1.83481),
    (-5.0262, 0.61037, None),
    (INF, 2.46092, None),  # 5
    (-4.9699, 1.38991, 1.8061),
    (-3.405, 0.59011, None),
    (-4.4015, 0.5, 1.84666),
    (15.7131, 0.216, None),
    (31.958, 3.18347, 1.83481),  # 10
    (-5.3586, 4.62395, None),
    (INF, 1.78, 1.5168),
    (INF, -0.04257863, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6285516B1/embodiment-3")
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
