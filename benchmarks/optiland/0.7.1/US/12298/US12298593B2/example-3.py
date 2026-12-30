"""Wide-angle lens, 13 elements, 20.27 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 6.0162e-06, 6.79387e-09, -4.02993e-11, 1.20323e-13, -1.5113e-16),
    19: (-1.0, -4.87007e-05, -8.95876e-08, -3.14165e-10, -2.43481e-12, -2.386e-14),
    23: (4.5636, 0.000108484, -7.41132e-07, 6.01375e-09, -3.07989e-11, 7.9304e-14),
    25: (0.0, -6.01745e-05, 3.38304e-07, -1.5892e-09, 5.05882e-12, -6.568e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (97.122, 2.5, 1.744),  # 1
    (25.5141, 8.5243, None),
    (54.3787, 2.0, 1.58887),
    (19.3078, 12.0516, None),
    (-2541.0384, 4.4832, 1.903658),  # 5
    (-89.4461, 3.2029, None),
    (-55.7529, 4.8378, 1.62004),
    (31.5163, 8.0322, 1.8515),
    (-603.105, 0.2, None),
    (44.5738, 5.5569, 1.8515),  # 10
    (-295.577, 5.6165, None),
    (INF, 0.0, None),
    (56.3391, 4.1355, 1.49782),
    (-77.0418, 2.0843, 1.80809),
    (274.8271, 2.2463, None),  # 15
    (150.0, 1.6, 1.48749),
    (INF, 2.0, None),
    (INF, 8.5521, None),
    (-43.8243, 1.2, 1.860999),
    (-57.8611, 1.393, None),  # 20
    (70.5507, 6.9944, 1.49782),
    (-17.1866, 3.6056, None),
    (-32.2891, 1.3, 1.68948),
    (34.1671, 2.2422, None),
    (37.1466, 3.3825, 1.832199),  # 25
    (INF, 16.2621, None),
    (INF, 1.6, 1.5168),
    (INF, 1.0, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12298593B2/example-3")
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
