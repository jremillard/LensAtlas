"""Camera lens, 4 elements, 4.65 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (11.103, -0.014213, 0.0086552, 0.0),
    2: (-3397.4, -0.00089603, 0.016841, 0.0),
    4: (0.10519, 0.02257, -0.0077753, 0.0),
    5: (0.0, -0.013744, -0.0081406, 0.0),
    6: (-0.88511, 0.15727, -0.018466, 0.0062187),
    7: (-0.91798, 0.033812, 0.012347, 0.00018772),
    8: (-9.0831, 0.0061655, -0.00073921, 0.0),
    9: (-186170000000.0, 0.011536, -0.0013339, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.61, 0.5, 1.6889),  # 1
    (-27.14, 0.05, None),
    (INF, 0.05, None),
    (3.02, 1.15, 1.5891),
    (-4.49, 1.62, None),  # 5
    (-0.6, 0.5, 1.5839),
    (-1.05, 0.05, None),
    (2.52, 1.58, 1.5256),
    (134.8, 1.51, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7095570B2/embodiment-4")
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
