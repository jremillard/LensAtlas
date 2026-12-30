"""Wide-angle projection lens with a long back distance, 91.52 mm, F/4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 1885.086  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.0592e-07, 1.6167e-11, -2.8644e-14, 3.622e-17, -1.2681e-20, 1.7418e-24),
    10: (0.0, -1.8003e-06, 5.1642e-10, -2.7362e-12, 6.2083e-16, 3.0851e-18, -3.0618e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (112.8827, 8.0, 1.49354),  # 1
    (47.0795, 80.18, None),
    (-83.8357, 3.0, 1.79014),
    (27.1015, 12.0, 1.79192),
    (-160.8239, 11.78, None),  # 5
    (INF, 3.9111, None),
    (376.5779, 13.0, 1.51872),
    (-29.542, 3.0, 1.81264),
    (-282.5645, 9.9778, None),
    (-80.4535, 9.0, 1.49354),  # 10
    (-54.6521, 1.0, None),
    (-360.6606, 17.0, 1.51872),
    (-46.7772, 235.65, None),
    (INF, 2.5, 1.52458),
    (INF, 0.7475847, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218480A/table-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
