"""US12817152B2/example-9: camera lens, 8 elements, 33.589 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 33.589 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (109.44362, 0.753, (1.68948, 31.02)),  # 1
    (16.59289, 0.2, None),
    (18.52521, 1.798, (1.9165, 31.6)),
    (53.86647, 1.25, None),
    (INF, 6.14, None),  # 5: stop
    (19.0797, 4.0, (1.883, 39.22)),
    (-33.62189, 1.145, (1.69895, 30.13)),
    (25.52515, 3.248, None),
    (-10.66303, 1.5, (1.80301, 25.53)),
    (-15.71497, 1.56, None),  # 10
    (120.06667, 5.089, (1.77535, 50.3)),
    (-26.6603, 14.044, None),
    (-22.96384, 1.2, (1.85025, 30.05)),
    (-86.09314, 0.1, None),
    (156.16975, 4.124, (1.883, 39.22)),  # 15
    (-218.6842, 6.761, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.0, -3.4772634e-05, 1.2858645e-06, -2.2859478e-08, 1.6870353e-10, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -4.2113873e-05, 2.0500981e-06, -4.8021533e-08, 4.6913708e-10, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 5.2002728e-04, 3.7715522e-07, -3.2519041e-08, 3.9321407e-10, -2.8514724e-12, 3.4925368e-14, -2.0310519e-16, -9.9244973e-22),
    10: (0.0, 4.2869338e-04, -4.9785719e-08, -1.2961676e-08, -1.6062831e-11, 1.2489769e-12, 4.8441739e-15, -1.5434907e-16, 5.6899341e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12817152B2/example-9")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
