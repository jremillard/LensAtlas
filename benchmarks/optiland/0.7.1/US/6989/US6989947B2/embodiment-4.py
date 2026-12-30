"""Camera lens, 3 elements, 1 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3613, -0.5624, 4.831, 5.968, 122.9),
    2: (8.597, 0.9734, 12.65, 2723.0, -69730.0),
    4: (0.6578, 3.746, -760.6, 63390.0, -1482000.0),
    5: (-0.2619, 7.677, -1.595, 104.6, 2072.0),
    6: (27.6, -0.08532, 1.128, 9.013, -21.56),
    7: (-69.57, -3.844, 12.62, -33.05, 103.9),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.348, 0.3062, 1.525),  # 1
    (0.578, 0.0346, None),
    (INF, 0.0603, None),
    (-0.33, 0.2784, 1.525),
    (-0.275, 0.0139, None),  # 5
    (2.884, 0.2171, 1.525),
    (1.063, 0.251, None),
    (INF, 0.1392, 1.5),
    (INF, 0.1, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989947B2/embodiment-4")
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
out["f_L1"] = None  # this program cannot calculate it
out["f_L2"] = None  # this program cannot calculate it
out["f_L3"] = None  # this program cannot calculate it
print(json.dumps(out))
