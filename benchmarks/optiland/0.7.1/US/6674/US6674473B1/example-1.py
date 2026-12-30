"""Camera lens, 5 elements, 9.4 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 0.47  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.000356156, 3.16853e-09, 4.61305e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.2904, 7.1301, 1.85504),  # 1
    (31.5332, 0.25, None),
    (9.5862, 1.2, 1.48915),
    (3.3172, 3.6931, None),
    (INF, 1.2117, None),  # 5
    (-7.4389, 1.2, 1.85504),
    (285.9688, 2.2502, 1.73234),
    (-5.8435, 0.15, None),
    (11.4711, 12.8153, 1.60548),
    (-13.4741, 2.75, None),  # 10
    (INF, 1.0, 1.48915),
    (INF, 3.820889, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6674473B1/example-1")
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
