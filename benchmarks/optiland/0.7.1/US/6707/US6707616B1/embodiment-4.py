"""Lens with mirror for 157 nm wafer scanners, NA 0.65, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 20.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.40343e-09, 2.56808e-13, 2.90465e-18, -4.27034e-23),
    6: (0.0, 6.22527e-09, 6.49449e-14, -5.06658e-19, 3.5749e-25),
    7: (0.0, 9.43076e-09, 2.56514e-13, 3.03718e-18, 2.42059e-22),
    11: (0.0, 9.43076e-09, 2.56514e-13, 3.03718e-18, 2.42059e-22),
    12: (0.0, 6.22527e-09, 6.49449e-14, -5.06658e-19, 3.5749e-25),
    16: (0.0, 6.09993e-09, 7.65145e-14, 8.40211e-19, 1.38482e-23),
    19: (0.0, 4.81334e-09, 2.66384e-14, -1.49214e-18, 2.65666e-23),
    21: (0.0, -2.70625e-08, -1.30088e-13, 1.21888e-19, -4.49102e-22),
    26: (0.0, -4.63518e-09, -3.81221e-13, 1.50702e-17, -4.89031e-22),
    30: (0.0, -1.95812e-07, 2.41786e-11, -2.01056e-14, 1.42658e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10.0, 1.56),  # 1
    (INF, 18.0, None),
    (-372.4839, 19.2, 1.56),
    (2824.40505, 107.691386, None),
    (441.56209, 38.0, 1.56),  # 5
    (-467.54839, 632.035292, None),
    (-181.16467, 24.0, 1.56),
    (-2171.42736, 34.435069, None),
    (-295.94748, -34.435069, "mirror"),
    (-2171.42736, -24.0, 1.56),  # 10
    (-181.16467, -632.035292, None),
    (-467.54839, -38.0, 1.56),
    (441.56209, -8.6, None),
    (INF, 410.0, "mirror"),
    (INF, -96.164001, "mirror"),  # 15
    (-248.89382, -40.0, 1.56),
    (-270.80367, -211.283468, None),
    (-1633.27164, -50.0, 1.56),
    (439.76407, -84.131385, None),
    (-187.72487, -42.0, 1.56),  # 20
    (-508.63497, -38.738249, None),
    (INF, -19.402019, None),
    (-312.4216, -30.0, 1.56),
    (-545.38881, -68.496963, None),
    (-133.13377, -40.0, 1.56),  # 25
    (-678.53406, -2.925194, None),
    (-186.0022, -35.0, 1.56),
    (-305.2879, -0.1, None),
    (-145.48941, -46.223784, 1.56),
    (4767.12784, -6.0, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6707616B1/embodiment-4")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
