"""Camera lens, 3 elements, 26.39 to 49.6 mm, f/6.35 to 11.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (19.9535, 5.379005),
    2: (15.5227, 14.32366),
    3: (10.8598, 32.014048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.794321, -0.000346085, 5.6779e-05, -6.50261e-07, -8.76053e-08),
    2: (-29.88028, 0.000142357, 9.80052e-05, 2.91605e-06, 3.35776e-08),
    3: (-20.0, -0.000673834, -7.00292e-06, 8.82496e-06, -4.54392e-07),
    4: (0.219663, -0.000286855, -6.99632e-06, -8.83949e-07, 7.85818e-09),
    5: (-0.296758, -0.000106986, -2.35967e-06, 6.52256e-08, -4.93713e-10),
    6: (-2064.763, -7.51705e-05, 8.45288e-07, -4.22464e-09, 5.07331e-12),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius, thickness, index."""
    return [
        (-13.6495, 1.10013, 1.734826),  # 1
        (1621.7, 0.79621, None),
        (87.2737, 2.922, 1.492609),
        (-6.04327, d4, None),
        (-13.3418, 1.0, 1.55385),  # 5
        (-1907.72, d6, None),  # 6
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6147813A/example-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
