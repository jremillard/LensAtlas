"""Compact projection lens f/1.51, 11 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.57  # no value depends on it
DISTANCE = 554.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (1.198, -0.000207372, 2.905334e-06, -3.700038e-07, 7.6212144e-09, -8.635933e-12, 9.958937e-13),
    9: (1.198, 4.274991e-05, -7.138982e-06, 2.373235e-07, -1.047015e-08, 1.56721e-10, 1.446977e-12),
    10: (-76.0, 0.0001698438, -1.482288e-05, 5.716697e-07, -2.080512e-08, 4.633158e-10, -3.679977e-12),
    11: (-11.953, -0.0020821456, 0.00035165299, -2.94421e-05, 1.3350247e-06, -3.1413165e-08, 3.0056713e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.645, 2.8, 1.8348),  # 1
    (185.8313, 0.8, 1.48749),
    (3.6343, 2.0, None),
    (INF, 1.65, None),
    (-4.8128, 0.6, 1.84665),  # 5
    (13.54, 3.8, 1.88299),
    (-7.1681, 0.3, None),
    (18.2242, 3.8, 1.49167),
    (-13.149, 2.869636, None),
    (49.1676, 12.0, 1.4948),  # 10
    (-7.8868, 1.81, None),
    (INF, 0.63, 1.51633),
    (INF, 0.0, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8995062B2/example-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
