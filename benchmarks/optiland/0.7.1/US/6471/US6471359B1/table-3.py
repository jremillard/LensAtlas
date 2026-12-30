"""Wide projection lens for a flat television, 12.172 mm, field 76.2 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.61  # no value depends on it
DISTANCE = 560.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.300474, 3.93322e-07, -1.29511e-10, -7.61463e-15, -1.16965e-18),
    2: (-9.289157, -5.59233e-07, 8.98122e-11, -1.72015e-14, -1.67674e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (185.85848, 7.8, 1.492),  # 1
    (97.40266, 4.6, None),
    (405.91275, 3.2, 1.755199),
    (87.34872, 21.727393, 1.516798),
    (-224.08248, 6.693089, None),  # 5
    (46.98371, 2.6, 1.744002),
    (18.29422, 13.165295, None),
    (-28.05156, 1.8, 1.744002),
    (28.05156, 10.6, 1.603419),
    (-78.48956, 9.790251, None),  # 10
    (105.5512, 7.2, 1.698944),
    (-105.5512, 52.831551, None),
    (INF, 13.408848, None),
    (-152.257, 2.8, 1.716998),
    (17.49745, 9.494726, 1.755199),  # 15
    (-68.96429, 4.537513, None),
    (108.45527, 8.647337, 1.487489),
    (-19.79304, 2.2, 1.755198),
    (33.97477, 8.717297, 1.487489),
    (-60.44431, 0.4, None),  # 20
    (66.78502, 9.401764, 1.60311),
    (-42.17616, 14.0, None),
    (INF, 1.0, 1.516798),
    (INF, 1.5, None),
    (INF, 28.8, 1.647689),  # 25
    (INF, 25.9, 1.846662),
    (INF, 0.7, 1.516798),
    (INF, 2.484934, None),
    (INF, 1.1, 1.516798),
    (INF, 0.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6471359B1/table-3")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
