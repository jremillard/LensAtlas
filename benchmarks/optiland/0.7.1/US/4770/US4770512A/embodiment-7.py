"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 9.0512e-07, 3.1877e-10, -1.399e-13, 4.9195e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (141.0631, 8.888, 1.60311),  # 1
    (75.318, 45.6606, None),
    (-1379.1765, 14.362, 1.54771),
    (-219.4714, 3.5468, None),
    (598.1856, 5.2636, 1.58904),  # 5
    (126.0424, 37.4837, None),
    (96.511, 11.1975, 1.816),
    (144.357, 7.5869, None),
    (130.519, 20.3422, 1.816),
    (-206.9942, 0.8684, None),  # 10
    (-502.77, 5.0635, 1.63854),
    (116.9654, 11.6916, None),
    (INF, 17.5876, None),
    (-72.6506, 9.4994, 1.51742),
    (-90.6333, 10.2639, None),  # 15
    (-69.3864, 5.9412, 1.84666),
    (314.2332, 25.2397, 1.7725),
    (-82.6406, 0.345, None),
    (2969.0568, 16.9676, 1.816),
    (-120.853, 130.690745, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4770512A/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_I"] = focal_length(build(ROWS[0:4], first=1))
out["f_In"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
