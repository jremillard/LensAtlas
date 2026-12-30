"""Projection television lens with field lens, 13.5 mm F/2.4, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.68  # no value depends on it
DISTANCE = 1118.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (-0.8425811, -4.3091435e-07, 2.064449e-10, 7.3364344e-12, -4.1993887e-14),
    26: (-1.077945, -5.5224757e-06, -4.186239e-08, -6.3429754e-11, 7.7374846e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (70.21306, 1.439945, 1.72825),  # 1
    (48.29054, 8.367971, None),
    (64.5281, 1.200119, 1.78472),
    (45.21206, 11.43699, None),
    (89.31451, 11.90622, 1.761819),  # 5
    (-383.3717, 2.78592, None),
    (78.11034, 6.481605, 1.58913),
    (24.75586, 14.47902, None),
    (-83.51015, 1.200062, 1.51849),
    (37.77846, 18.8703, None),  # 10
    (155.2491, 12.39085, 1.60311),
    (-38.50033, 0.1999952, None),
    (-143.5822, 1.199808, 1.58913),
    (32.72458, 22.54605, None),
    (53.15846, 15.73388, 1.755199),  # 15
    (-511.9763, 5.819552, None),
    (-51.85663, 23.99732, 1.51742),
    (-48.7413, 9.999685, None),
    (-64.26419, 9.118378, 1.755199),
    (35.69465, 5.492919, 1.618),  # 20
    (-59.58768, 1.96161, None),
    (-314.3808, 2.0, 1.5927),
    (-994.1254, 1.893011, None),
    (52.42063, 17.86148, 1.66672),
    (-119.3357, 48.0, None),  # 25
    (30.0, 6.0, 1.5168),
    (INF, 1.1, None),
    (INF, 2.74, 1.471693),
    (INF, 1.587231, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6577455B2/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_front"] = focal_length(build(ROWS[0:25], first=1))
print(json.dumps(out))
