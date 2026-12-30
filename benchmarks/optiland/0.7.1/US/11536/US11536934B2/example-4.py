"""Camera lens, 13 elements, 24.17 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 5.71246e-07, 1.21825e-10, -4.21716e-12, 0.0),
    23: (0.0, -4.98667e-05, 1.03329e-07, -1.12065e-10, 1.114e-13),
    24: (0.0, -1.40628e-05, 6.57763e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (76.928, 1.5, 1.497),  # 1
    (24.596, 12.35, None),
    (-2212.76, 1.8, 1.437),
    (29.702, 9.88, None),
    (-68.477, 2.0, 1.80809),  # 5
    (532.444, 7.03, 1.88202),
    (-44.391, 5.0, None),
    (53.281, 4.03, 2.00069),
    (263.646, 2.0, None),
    (100.0, 10.0, 1.437),  # 10
    (-40.0, 2.0, 1.64769),
    (26.278, 4.0, None),
    (35.528, 11.19, 1.55032),
    (-35.595, 0.0, None),
    (INF, 2.0, None),  # 15
    (52.686, 1.5, 1.437),
    (31.79, 10.26, None),
    (36.504, 3.53, 1.72916),
    (81.01, 2.0, None),
    (50.233, 2.0, 1.90366),  # 20
    (26.769, 6.71, 1.497),
    (-53.166, 11.32, None),
    (-40.0, 1.5, 1.497),
    (-2000.0, 9.0, None),
    (INF, 1.6, 1.5168),  # 25
    (INF, 1.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11536934B2/example-4")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[23:-1])
print(json.dumps(out))
