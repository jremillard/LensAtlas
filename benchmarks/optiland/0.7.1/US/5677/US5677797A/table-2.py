"""Magnifier with relay for a head-worn display, 15 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.1704e-05, -3.6411e-07, 1.3398e-10, 4.1023e-12, 1.179e-14, -4.1968e-17),
    5: (0.0, 3.0781e-07, 4.4689e-10, 2.3489e-12, 1.7847e-15, -4.0405e-18, 1.4447e-21),
    7: (-3.0, 1.4779e-05, -2.0056e-07, -4.8487e-10, -6.9824e-12, -1.051e-13, -8.4476e-16),
    8: (0.0, 2.075e-06, -1.2019e-06, 4.6685e-09, 7.2707e-11, -3.4242e-13, -1.3501e-14),
    10: (4.9135, -0.00068936, 3.8754e-07, 1.5668e-08, 3.1562e-10, -3.0903e-12, -9.3135e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 20.0, None),  # 1
    (-18.1187, 8.0, 1.491),
    (-14.7612, 64.32226, None),
    (119.263, 5.0, 1.491),
    (-40.9946, 114.3322, None),  # 5
    (15.5581, 11.0, 1.491),
    (-23.5326, 1.38349, None),
    (-24.6896, 2.0, 1.595),
    (-83.0367, 12.84186, None),
    (258.1861, 5.0, 1.491),  # 10
    (-11.3889, 8.7229, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677797A/table-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
