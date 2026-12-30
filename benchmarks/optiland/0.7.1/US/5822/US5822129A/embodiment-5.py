"""Projection lens, 8 elements, 22.93 mm, f/3.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 230.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.5534e-06, -4.2123e-09, 3.1603e-12),
    2: (0.0, 6.5891e-06, -7.3674e-09, 2.4265e-12),
    5: (0.0, -1.0243e-05, -2.8012e-08, 1.1311e-10),
    6: (0.0, 4.1735e-06, 3.7607e-09, 1.1348e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (96.6983, 7.0, 1.49084),  # 1
    (98.0, 5.0, None),
    (179.0926, 2.0, 1.516799),
    (21.0544, 58.0, None),
    (-32.9281, 5.0, 1.49084),  # 5
    (-30.0, 6.0, None),
    (-413.4146, 15.0, 1.612716),
    (-30.4879, 5.0, None),
    (86.3419, 2.0, 1.755204),
    (33.0, 7.0, 1.612716),  # 10
    (51.6689, 5.0, None),
    (56.5014, 15.0, 1.612716),
    (-37.0, 2.0, 1.755204),
    (-155.2089, 6.0, None),
    (INF, 40.0, 1.620046),  # 15
    (INF, 9.3004, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5822129A/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["img"] = focus(lens)
print(json.dumps(out))
