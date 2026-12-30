"""US6509937B1: projection television lens, 74.845 mm, F/1.2, table 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d13
    1: (769.62, 25.667, 0.00035122),
    2: (914.09, 24.938, 0.00050988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.8613e-06, -1.8989e-09, -2.9314e-13, 3.1437e-16, 2.4888e-19, -1.1204e-22),
    2: (0.0, -6.8547e-07, -1.7975e-09, -3.5006e-14, 3.6142e-16, 3.8632e-19, -1.9462e-22),
    6: (0.0, 3.3404e-07, 2.3931e-10, -6.2079e-15, 1.5823e-17, 3.2768e-20, -4.1761e-24),
    8: (0.0, 7.1871e-07, -4.6576e-11, 3.6037e-12, -4.3464e-15, 2.5061e-18, -7.041e-22),
    9: (0.0, 1.1535e-06, 3.1888e-09, -4.8449e-12, 8.7456e-15, -6.8576e-18, 2.0314e-21),
    10: (0.0, -5.7576e-06, 1.2679e-08, -2.9154e-11, 3.5194e-14, -2.1932e-17, 5.3846e-21),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (63.4053, 9.0, 1.49378),  # 1
        (75.4496, 9.25786, None),
        (INF, 5.0, None),
        (85.5724, 20.0, 1.64129),
        (-121.4048, 1.0, None),  # 5
        (255.2564, 8.0, 1.49378),
        (283.5134, 7.35659, None),
        (-487.8761, 10.0, 1.49378),
        (-106.1456, d9, None),
        (-47.6447, 4.0, 1.49378),  # 10
        (-45.0, 11.5, 1.4474),
        (INF, 14.6, 1.56301),
        (-350.0, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6509937B1/table-5")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
