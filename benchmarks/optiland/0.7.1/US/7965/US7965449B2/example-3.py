"""Projection lens, 14 elements, 9.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d6, d9, d27
    1: (19.47, 19.82, 0.01228813),
    2: (17.91, 21.38, 0.007373149),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.2, 0.00016536706, 1.9462419e-05, -6.1389797e-07, 3.2220995e-09, 1.1448297e-10, -3.378406e-13, -1.8923987e-14, -1.5559815e-16, -3.8305295e-19, 7.4877258e-20, 0.0, 0.0, 0.0, 0.0),
    2: (-4.7978309, 0.00020873914, 9.7600268e-06, -1.1003638e-07, -4.789774e-09, -6.0840984e-11, 4.5406167e-13, 3.890026e-14, 6.1910785e-16, 8.1640641e-18, -4.7479653e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-1.0, 0.0, 2.2954828e-05, -4.4613019e-06, 1.3453631e-07, 4.2498147e-08, -3.0598722e-09, -3.1216044e-11, 5.9253708e-12, -7.2672451e-15, 5.2045367e-16, 1.1521679e-16, 1.1998512e-17, 2.8205726e-19, -1.3669204e-19),
    20: (-1.0, 0.0, 3.3004816e-05, -4.602621e-06, 2.9236019e-07, 4.5018007e-09, 7.6313118e-10, -2.262982e-10, 1.0191875e-11, 4.5810261e-15, 6.7639368e-16, 2.9016377e-17, -3.8795886e-18, 3.9118847e-19, -8.2761988e-20),
}  # fmt: skip


def rows(d6, d9, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-71.429, 7.0, 1.491),  # 1
        (-423.409, 10.0, None),
        (36.171, 2.2, 1.5168),
        (23.118, 7.37, None),
        (137.0, 1.8, 1.84666),  # 5
        (17.446, d6, None),
        (-24.089, 1.5, 1.64),
        (43.321, 5.0, 1.64769),
        (-31.838, d9, None),
        (44.18, 3.09, 1.84666),  # 10
        (-425.885, -1.0, None),
        (INF, 9.5, None),
        (26.663, 1.2, 1.83481),
        (17.241, 8.4, 1.48749),
        (-29.865, 0.1, None),  # 15
        (-28.571, 1.5, 1.83481),
        (24.719, 7.95, 1.5168),
        (-30.757, 1.95, None),
        (957.189, 3.2, 1.51007),
        (-200.0, 2.22, None),  # 20
        (-162.015, 1.5, 1.84666),
        (31.818, 7.24, 1.497),
        (-56.569, 0.4, None),
        (52.067, 8.79, 1.497),
        (-33.722, 12.2, None),  # 25
        (INF, 26.3, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7965449B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
