"""Wide-angle lens, 13 elements, 20.4 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 8.02959e-06, 2.44201e-09, 1.15819e-11, -5.28374e-15, 2.0308e-17),
    19: (-1.0, -3.96671e-05, -9.87679e-08, 2.89585e-11, -4.23597e-12, -1.7965e-16),
    23: (0.5084, 0.000122824, -8.31232e-07, 5.29431e-09, -2.1401e-11, 3.563e-14),
    25: (0.0, -8.30036e-05, 4.42223e-07, -2.36224e-09, 7.62005e-12, -9.6482e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (89.6637, 2.3, 1.744),  # 1
    (29.1933, 8.8855, None),
    (80.9611, 2.0, 1.58887),
    (18.6119, 11.2072, None),
    (363.7622, 4.9254, 1.903658),  # 5
    (-101.1501, 2.7468, None),
    (-54.6987, 5.0, 1.62004),
    (32.2537, 8.4862, 1.8515),
    (1296.4983, 0.2, None),
    (45.2794, 5.998, 1.8515),  # 10
    (-141.1734, 5.7481, None),
    (INF, 0.0, None),
    (41.5816, 4.4074, 1.49782),
    (-76.5015, 1.2, 1.80809),
    (129.2012, 4.155, None),  # 15
    (INF, 2.0, None),
    (340.8668, 1.2, 1.48749),
    (102.221, 6.4768, None),
    (-96.3223, 2.0483, 1.860999),
    (-78.6357, 1.393, None),  # 20
    (60.1667, 7.9457, 1.49782),
    (-18.5027, 3.7053, None),
    (-27.6858, 1.3, 1.68948),
    (44.6169, 1.9137, None),
    (37.7956, 2.4912, 1.832199),  # 25
    (INF, 16.6751, None),
    (INF, 1.6, 1.5168),
    (INF, 1.0, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12298593B2/example-2")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[24:-1])
print(json.dumps(out))
