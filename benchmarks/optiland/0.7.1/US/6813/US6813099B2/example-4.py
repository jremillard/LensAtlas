"""Miniature camera lens, 4 elements, 3.952 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.00134157, -0.0115552, -0.0972356, 0.164161, -0.169526, 0.0593581),
    4: (-3.6429, -0.0787313, -0.0813418, 0.0689382, -0.0135061, -0.00146313),
    5: (-2.20465, -0.119476, 0.102295, -0.0496877, 0.030896, -0.00823237),
    6: (-1.11107, 0.0310033, 0.0214144, -0.00226865, -0.00188014, 0.000446605),
    7: (-4.23704, -0.000816271, 0.00175735, -0.00191328, 0.000488327, -5.69413e-05),
    8: (-0.814983, -0.0299336, 0.00455187, -0.00139696, 0.000181788, -1.40282e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.913, 0.93, 1.6968),  # 1
    (346.379, 0.18, None),
    (-20.92, 1.2, 1.525),
    (-1.41, 0.32, None),
    (-0.566, 0.8, 1.583),  # 5
    (-1.702, 0.1, None),
    (1.248, 1.04, 1.525),
    (2.707, 0.75, None),
    (INF, 0.3, 1.51633),
    (INF, 0.2, None),  # 10
    (INF, 0.4, 1.51633),
    (INF, 0.448438, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813099B2/example-4")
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
