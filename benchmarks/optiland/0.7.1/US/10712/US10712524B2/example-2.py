"""Camera lens, 12 elements, 85 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -4.02307e-07, -6.39223e-11, -4.11373e-14, -1.41683e-17, 1.44962e-20, 2.79592e-24, -2.72812e-27),
    4: (0.0, -4.02307e-07, -6.39223e-11, -4.11373e-14, -1.41683e-17, 1.44962e-20, 2.79592e-24, -2.72812e-27),
    19: (7.88575, 3.04672e-07, 3.32275e-10, -1.04662e-12, 1.27587e-15, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (121.371, 3.33, 1.84666),  # 1
    (222.042, 0.22, None),
    (69.664, 0.0, 2.31872),
    (69.664, 9.9, 1.497),
    (-77761.066, 0.15, None),  # 5
    (40.105, 12.21, 1.59522),
    (159.244, 0.0, None),
    (159.244, 2.89, 1.72047),
    (30.35, 6.08, None),
    (67.763, 6.76, 1.7725),  # 10
    (-692.244, 0.0, None),
    (-692.244, 3.65, 1.72047),
    (33.652, 8.02, None),
    (INF, 7.85, None),
    (-35.775, 1.95, 1.6727),  # 15
    (63.478, 10.17, 1.881),
    (-50.818, 0.15, None),
    (247.394, 4.15, 1.854),
    (-137.022, 0.8, None),
    (257.38, 2.03, 1.71736),  # 20
    (74.361, 3.5, 1.881),
    (602.285, 39.694655, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10712524B2/example-2")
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
