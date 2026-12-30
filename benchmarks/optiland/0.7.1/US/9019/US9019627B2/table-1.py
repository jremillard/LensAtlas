"""Miniature camera lens, 5 elements, 3.788 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.08592385, 0.000828, 0.027814, -0.04349, 0.042159, 0.027193, -0.05462, 0.020833),
    3: (0.0, 0.065159, -0.04025, 0.045417, -0.02977, -0.00524, 0.0, 0.0),
    4: (0.0, -0.03236, 0.059999, -0.04594, -0.0242, 0.005705, -0.00335, 0.0),
    5: (-0.1483306, -0.07041, 0.134261, -0.06603, -0.01376, 0.041003, -0.01415, 0.010503),
    6: (0.0, -0.08603, 0.004121, -0.00301, -0.00928, 0.014164, 0.001061, 0.0),
    7: (57.92265, -0.08254, -0.00423, 0.004404, -0.01452, 0.006681, 0.000203, 0.000558),
    8: (34.81803, -0.07029, 0.029421, -0.01076, -0.00014, 0.000342, 3.07e-05, 0.0),
    9: (-3.732322, -0.07798, 0.038966, -0.00271, -0.00127, 0.000157, 0.0, 0.0),
    10: (-0.8002928, -0.00639, 0.005213, 0.000367, -0.00013, -4.58e-06, 1.39e-06, 0.0),
    11: (-10.8696, -0.04498, 0.010501, -0.00218, 0.000206, -6e-06, 3.01e-08, 4.54e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.3145444, None),  # 1
    (1.576389, 0.5060648, 1.5441),
    (-19.23017, 0.08299641, None),
    (5.684401, 0.2, 1.6355),
    (1.732757, 0.5446903, None),  # 5
    (61.64659, 0.4338082, 1.5441),
    (-10.83543, 0.5638359, None),
    (-9.246462, 0.5977102, 1.5441),
    (-1.07823, 0.3426267, None),
    (-2.98641, 0.3, 1.5441),  # 10
    (1.488291, 0.22, None),
    (INF, 0.2, 1.5168),
    (INF, 0.60816269, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9019627B2/table-1")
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
# From surface 11, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
print(json.dumps(out))
