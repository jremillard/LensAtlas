"""Phone camera lens, 4 elements, 4.7 mm, f/2.08, embodiment 3. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.37539, 0.012801, 0.0068695, 0.0),
    2: (15.098, -0.003294, -0.025345, 0.0),
    4: (1.3544, -0.021703, -0.0063127, -0.0081155),
    5: (-1.2296, -0.0033113, -0.011439, 0.0),
    6: (1.966, 0.0093712, 0.0027884, 0.0),
    7: (-4.0965, -0.030803, 0.0057752, 0.0),
    8: (0.0, -0.0017624, 0.00015002, 0.0),
    9: (-9.6398, -0.0094524, 7.8945e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.9, 1.22, 1.5091),  # 1
    (5.28, 0.1, None),
    (INF, 0.63, None),
    (-1.51, 1.18, 1.5091),
    (-1.49, 0.05, None),  # 5
    (-4.39, 1.46, 1.5091),
    (-1.13, 0.1, None),
    (INF, 0.5, 1.5839),
    (1.42, 0.44, None),
    (INF, 1.32, None),  # 10
    (INF, 0.04513275, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6950246B2/embodiment-3")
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
out["image"] = focus(lens)
print(json.dumps(out))
