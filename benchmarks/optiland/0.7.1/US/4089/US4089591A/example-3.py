"""Camera lens, 9 elements, 1 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    10: (-1.0, -1.1482231),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.76825, 0.07029, 1.61772),  # 1
    (1.0587, 0.606421, None),
    (1.52799, 0.1, 1.78831),
    (6.01587, 0.04, None),
    (6.01587, 0.16462, 1.78831),  # 5
    (-4.1843, 0.002756, None),
    (0.98508, 0.239812, 1.78831),
    (-14.2181, 0.210869, 1.71736),
    (0.85922, 0.204805, None),
    (-51.95935, 0.052373, 1.54814),  # 10
    (0.90368, 0.162631, None),
    (-0.82289, 0.041347, 1.7618),
    (0.95715, 0.206734, 1.78831),
    (-0.81701, 0.002756, None),
    (1.46318, 0.121284, 1.78831),  # 15
    (-2.14293, 0.71784, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4089591A/example-3")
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
out["bf"] = focus(lens)
print(json.dumps(out))
