"""Camera lens, 5 elements, 29.078 mm. Optiland 0.7.1.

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
DISTANCE = 186.993  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 2.6946e-05, -9.2516e-07, 1.0629e-08, 6.4435e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.928, 2.657, 1.6968),  # 1
    (32.438, 1.043, None),
    (-52.226, 1.022, 1.7552),
    (24.328, 1.533, None),
    (INF, 0.269, None),  # 5
    (INF, 0.48, 1.5),
    (32.786, 0.02, 1.7),
    (INF, 0.5, 1.5),
    (INF, 0.1, None),
    (21.906, 4.831, 1.6237),  # 10
    (-29.369, 6.175, None),
    (-7.218, 2.044, 1.4922),
    (-14.761, 16.53408, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5068679A/liquid-crystal-index-1-7")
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
out["bf_infinity"] = focus(lens)
lens = build(ROWS, distance=DISTANCE)
out["image_distance"] = focus(lens)
print(json.dumps(out))
