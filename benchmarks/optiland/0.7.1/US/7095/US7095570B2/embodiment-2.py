"""Camera lens, 4 elements, 4.78 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (4.0464, -0.0096372, 0.0072983),
    2: (-1653.7, -0.0055816, 0.018873),
    4: (0.0042301, 0.017901, -0.0071867),
    5: (0.0, -0.021804, -0.010665),
    6: (-0.82163, 0.18614, 0.0073802),
    7: (-1.1681, 0.05498, 0.010262),
    8: (-7.5428, -8.9832e-05, -0.00013689),
    9: (-186170000000.0, 0.0094142, -0.0012653),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-7.73, 0.5, 1.5839),  # 1
    (-18.73, 0.05, None),
    (INF, 0.05, None),
    (2.27, 1.2, 1.5256),
    (-4.91, 1.21, None),  # 5
    (-0.63, 0.5, 1.5839),
    (-1.09, 0.05, None),
    (3.27, 1.95, 1.5256),
    (59.09, 1.51, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7095570B2/embodiment-2")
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
