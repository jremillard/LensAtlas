"""Infrared projection lens of three plastic lenses, f/1.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.056  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-271.57, 0.38647, -53.816, 1210.3, -15206.0, 98941.0, -261480.0),
    3: (0.79206, 0.41079, -6.9747, 63.692, -198.13, 12.478, 649.76),
    4: (-0.62303, -1.2893, 0.90844, 109.98, -777.47, 2250.3, -2529.8),
    5: (-1.2592, -0.19781, -2.1376, 15.038, -43.836, 60.617, -32.932),
    6: (-500.02, 0.58242, -0.53947, -0.2236, 0.49685, 0.040492, -0.162),
    7: (5.9234, 0.0059071, 0.64507, -2.0498, 2.3596, -1.0034, 0.078511),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.03, None),  # 1
    (-3.741, 0.5, 1.6186),
    (-0.77, 0.336, None),
    (-0.428, 0.55, 1.6186),
    (-0.531, 0.03, None),  # 5
    (4.577, 0.682, 1.6186),
    (-3.808, 0.714, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12535656B2/embodiment-9")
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
