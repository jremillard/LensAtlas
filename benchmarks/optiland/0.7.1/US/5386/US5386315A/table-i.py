"""Low light lens for near infrared, 20 mm F/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.8  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (8.96959, 1.150413521299e-05, -1.459950229559e-07, -5.096886565018e-11, 4.256615968992e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (76.9493, 4.064, 1.453322),  # 1
    (72.8853, 7.112, None),
    (35.114992, 3.999992, 1.681792),
    (17.810988, 11.928221, None),
    (31.901384, 3.944, 1.764913),  # 5
    (93.5736, 6.075248, None),
    (INF, 2.032, 1.51078),
    (INF, 3.069742, None),
    (INF, 2.9464, None),
    (20.599908, 7.0, 1.681792),  # 10
    (-20.600162, 2.1375, 1.764913),
    (16.462756, 2.661412, None),
    (20.600162, 5.5, 1.681792),
    (-34.8361, 0.127, None),
    (11.647678, 3.5625, 1.681792),  # 15
    (10.276078, 2.54, None),
    (19.70532, 2.5, 2.524186),
    (27.673808, 1.0, None),
    (35.114992, 1.75, 2.524186),
    (17.810988, 3.0, None),  # 20
    (INF, 5.6, 1.453322),
    (INF, 0.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5386315A/table-i")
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
out["back_focus"] = focus(lens)
print(json.dumps(out))
