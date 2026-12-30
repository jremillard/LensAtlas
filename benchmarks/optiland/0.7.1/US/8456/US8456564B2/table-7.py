"""Camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2768, -0.03937, -0.2964, 1.478, -3.81, -4.172, 25.98, -25.03, 9.604, 2.944),
    4: (20.43, 0.02874, -0.4788, 3.302, -14.1, 3.198, 54.92, 13.66, -30.19, -327.1),
    5: (-93.87, -0.5688, 0.9324, -5.773, 5.954, 11.31, -59.86, -29.47, -79.38, -239.5),
    8: (20.8, 0.1618, 0.05781, -0.06961, -0.03632, 0.02855, 0.01611, -0.007643, -0.01873, 0.05595),
    11: (-1000.0, 0.1294, -0.1376, 0.04805, 0.007376, -0.008223, -0.001401, 0.001201, 0.0002209, -0.0001167),
    12: (-10.25, 0.08523, -0.0179, 0.0007431, -3.752e-05, 0.0003178, -5.945e-05, 0.0, 0.0, 0.0),
    15: (-1000.0, 0.2224, -0.3203, 0.1521, -0.01798, -0.005086, 0.0004892, 0.0002648, 3.593e-05, -1.856e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.923, 0.33, 1.507),  # 1
    (INF, 0.3, 1.53),
    (INF, 0.08, 1.574),
    (5.0, 0.336, None),
    (-3.144, 0.075, 1.574),  # 5
    (INF, 0.359, 1.53),
    (INF, 0.1, 1.574),
    (-4.805, 0.05, None),
    (INF, 0.678, 1.53),
    (INF, 0.132, 1.574),  # 10
    (-277.22, 0.2, None),
    (-1.681, 0.05, 1.574),
    (INF, 0.3, 1.53),
    (INF, 0.1, 1.574),
    (15.376, 0.108, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456564B2/table-7")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
