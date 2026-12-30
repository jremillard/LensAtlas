"""Wide-angle projection lens for reflective liquid crystal panels, screen at 845 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.97, 2.37021e-06, -4.34844e-09, 7.08935e-12, -6.47949e-15, 1.52778e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (91.78096, 5.5, 1.4914),  # 1
    (30.0, 15.526601, None),
    (-174.79218, 5.5, 1.654852),
    (47.92606, 30.035094, None),
    (-692.00608, 10.0, 1.817727),  # 5
    (-96.46593, 27.308628, None),
    (198.52936, 10.0, 1.669311),
    (-219.20044, 38.228567, None),
    (INF, 0.1, None),
    (61.02136, 10.0, 1.48749),  # 10
    (-329.08394, 8.80559, None),
    (-1943.42005, 10.0, 1.7985),
    (47.99384, 2.128741, None),
    (156.53712, 8.133669, 1.7545),
    (-90.96977, 37.694214, None),  # 15
    (57.65593, 13.443351, 1.590333),
    (-254.27776, 0.1, None),
    (INF, 36.0, 1.5168),
    (INF, 5.999753, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6315415B1/examples-1-and-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
