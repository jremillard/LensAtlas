"""Camera lens for endoscopes, 5 elements, 18.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.94  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00043568, -7.4319e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.7725),  # 1
    (INF, 9.8, 1.7725),
    (INF, 1.0, 1.56384),
    (989.0, 1.0, None),
    (INF, 1.0, None),  # 5
    (11.1474, 3.0, 1.72916),
    (INF, 2.0, None),
    (-28.1387, 2.0, 1.7552),
    (5.0528, 1.7, None),
    (42.0446, 3.0, 1.762),  # 10
    (-34.699, 2.0653, None),
    (-86.4013, 3.0118, 1.72916),
    (-8.3636, 19.526, None),
    (INF, -0.4783518, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5876327A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_front"] = focal_length(build(ROWS[5:11], first=6))
out["f_focus"] = focal_length(build(ROWS[11:13], first=12))
print(json.dumps(out))
