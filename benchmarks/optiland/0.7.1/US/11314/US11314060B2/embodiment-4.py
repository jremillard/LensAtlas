"""Miniature camera lens, 6 elements, f/1.885. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.21487, -8.6894e-06, 0.0013297, -0.0050926, 0.032695, -0.062117, 0.069335, -0.029092, -0.0095101, 0.011145),
    2: (-7.5946, -0.086826, 0.14909, -0.15079, 0.052798, -0.014331, 0.039517, -0.0064888, -0.016275, 0.01632),
    3: (2.2267, -0.23029, 0.26215, -0.17028, -0.46799, 1.3446, -1.792, 1.4047, -0.60342, 0.1096),
    4: (-5.025, -0.13509, 0.20541, -0.19384, -0.024808, 0.11364, -0.028118, -0.046578, -0.041172, 0.065389),
    5: (-1683.0, -0.037046, -0.37938, 1.9012, -6.3585, 12.987, -16.763, 13.243, -5.9868, 1.2316),
    6: (112.67, -0.22785, -0.05045, 0.47891, -1.4506, 2.1795, -2.0288, 1.2163, -0.42299, 0.054892),
    7: (-669.74, -0.36131, 0.17609, 0.079447, -0.22517, 0.23276, -0.32151, 0.3586, -0.16668, 0.011939),
    8: (0.0, -0.26178, 0.085136, 0.15468, -0.239, 0.16719, -0.070619, 0.017084, -0.0061669, 0.0043827),
    9: (0.0, -0.037251, -0.12084, 0.048609, 0.085149, -0.13019, 0.073144, -0.023304, 0.0054186, -0.0006191),
    10: (-2.3693, 0.052713, -0.10994, 0.06695, -0.016789, 0.0098031, -0.0060935, 0.0016591, -0.00022242, 1.5544e-05),
    11: (-1.9065, -0.17386, 0.076933, -0.0091658, -0.0009106, 0.00020921, 3.1966e-05, -1.0803e-05, 1.0173e-06, -3.8362e-08),
    12: (-16.827, -0.12657, 0.065661, -0.025349, 0.0065348, -0.0010941, 0.00011136, -6.4255e-06, 1.7369e-07, 3.0508e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.674, 0.621, 1.5439),  # 1
    (4.025, 0.114, None),
    (3.303, 0.22, 1.6713),
    (2.631, 0.262, None),
    (14.921, 0.339, 1.5439),  # 5
    (15.997, 0.058, None),
    (-88.717, 0.245, 1.6713),
    (41.819, 0.333, None),
    (-4128.897, 0.531, 1.5439),
    (-1.511, 0.524, None),  # 10
    (-4.117, 0.294, 1.5352),
    (2.214, 0.678, None),
    (INF, 0.11, 1.5168),
    (INF, 0.5, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11314060B2/embodiment-4")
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
# From surface 12, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
out["f"] = focal_length(lens)
print(json.dumps(out))
