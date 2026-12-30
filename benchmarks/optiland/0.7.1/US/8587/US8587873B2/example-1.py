"""Wide-angle projection lens f/1.6, 13.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.69  # no value depends on it
DISTANCE = 1581.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.9540754, -0.00013386013, 2.3599201e-07, -8.0963531e-10, 7.8958509e-12, -4.1255848e-14, 7.840875e-17),
    2: (-1.174114, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 0.00027523436, -6.1926126e-06, 3.0932596e-07, -9.3925953e-09, 1.3114542e-10, -6.8564554e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.759585, 2.654092, 1.53116),  # 1
    (5.728749, 6.776198, None),
    (15.52823, 2.665589, 1.64049),
    (11.40413, 5.400266, None),
    (20.59942, 5.011797, 1.90679),  # 5
    (24.288, 3.488573, 1.72),
    (-22.41484, 2.290683, 1.5588),
    (21.21493, 5.162702, None),
    (INF, 4.58174, None),
    (-18.11202, 1.853676, 1.84665),  # 10
    (30.93641, 5.26255, 1.717),
    (-16.72721, 0.05295922, None),
    (145.7545, 4.0, 1.8348),
    (-41.14966, 0.02247284, None),
    (22.16669, 4.133519, 1.48656),  # 15
    (-117.6083, 3.093871, None),
    (INF, 17.5, 1.5168),
    (INF, 0.08, None),
    (INF, 3.63, 1.4883),
    (-39.56962, 2.0, None),  # 20
    (INF, 0.7, 1.51633),
    (INF, 0.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8587873B2/example-1")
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
