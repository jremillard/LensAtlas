"""Camera lens, 8 elements, 1 mm, f/1.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    8: (-1.0, -1.2093393, -1.4253367),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.57624, 0.057607, 1.62299),  # 1
    (0.97577, 0.597141, None),
    (1.42875, 0.271172, 1.78831),
    (-3.96903, 0.00562, None),
    (0.98993, 0.321753, 1.78831),  # 5
    (-2.34756, 0.160174, 1.7283),
    (0.76948, 0.244476, None),
    (-3.69407, 0.061822, 1.60859),
    (1.87809, 0.147529, None),
    (-0.73689, 0.044961, 1.7847),  # 10
    (1.83793, 0.185465, 1.78831),
    (-0.74765, 0.00281, None),
    (1.50255, 0.122238, 1.78831),
    (-2.10716, 0.73146, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4089591A/example-6")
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
