"""Camera lens, 4 elements, 4.5 mm, f/2.8. Optiland 0.7.1.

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
    1: (4.0292, -0.0092382, 0.005404, 0.0),
    2: (-1499.5, -0.012681, 0.020121, -0.0036133),
    4: (-0.042426, 0.016427, -0.0058708, 0.0),
    5: (0.0, -0.017116, -0.0079778, -0.0024473),
    6: (-0.85133, 0.19064, -0.0003902, -0.0015761),
    7: (-1.0134, 0.046367, 0.014527, -0.00047445),
    8: (-7.7917, 0.0043127, -0.00052307, 0.0),
    9: (-186170000000.0, 0.0089152, -0.0011493, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.51, 0.5, 1.5839),  # 1
    (-17.69, 0.05, None),
    (INF, 0.05, None),
    (2.37, 1.17, 1.5256),
    (-6.34, 1.27, None),  # 5
    (-0.62, 0.5, 1.5839),
    (-1.06, 0.05, None),
    (2.58, 1.77, 1.5256),
    (74.34, 1.65, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7095570B2/embodiment-1")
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
