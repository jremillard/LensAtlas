"""Camera lens, 7 elements, 68 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.2491e-05, -4.2177e-08, 1.1229e-08, 4.4337e-13, -8.5153e-17),
    10: (0.0, 0.00012975, 1.6095e-06, 2.7366e-08, -2.3507e-12, -4.3704e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.965, 4.5, 1.6968),  # 1
    (24.785, 1.8, None),
    (-35.651, 1.2, 1.64769),
    (11.098, 1.1, None),
    (19.423, 4.0, 1.7725),  # 5
    (-19.423, 0.15, None),
    (-28.159, 1.3, 1.4914),
    (-91.526, 1.3, None),
    (INF, 1.8, None),
    (-3334.333, 1.9, 1.584),  # 10
    (-18.682, 1.0, None),
    (-14.322, 2.43, 1.5927),
    (-6.557, 1.22, 1.85),
    (-38.379, 36.965, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4983026A/embodiment-5-converter")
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
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
