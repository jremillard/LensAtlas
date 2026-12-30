"""Wide-angle lens with a diffractive surface, 3 elements, 5.0304 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -8.205e-07, 3.599e-08, 2.7916e-08, -3.5372e-09),
    10: (0.0, 0.0010962, 2.1851e-05, 1.7086e-06, -4.4857e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.1841, 2.6305, 1.84666),  # 1
    (47.3824, 0.8494, None),
    (12.2804, 0.7131, 1.48749),
    (2.9021, 3.4903, None),
    (INF, 1.4054, None),  # 5
    (INF, 1.5, 1.45851),
    (40720.0, 0.0, 1001.0),
    (INF, 0.9958, None),
    (16.1274, 3.0, 1.762),
    (-5.4552, 0.25, None),  # 10
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.51633),
    (INF, 1.6, None),
    (INF, 0.75, 1.48749),
    (INF, 1.57, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978158A/example-7")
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
