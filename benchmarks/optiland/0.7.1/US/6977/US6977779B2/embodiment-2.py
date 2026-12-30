"""Phone camera lens of three plastic lenses, 3.7 mm, f/2.4, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (0.02, -0.049246, 0.11392, -0.11337, -0.16626, 0.038702, 0.25209, 0.0070395, -0.22697),
    3: (0.1846, 0.025741, -0.088401, -0.0176, -0.048302, 0.0037208, 0.06945, 0.0029505, -0.043145),
    4: (-0.945453, 0.22887, -0.013251, -0.12624, 0.31404, 0.001561, -0.17394, 0.0067735, 0.04017),
    5: (-6.2765, -0.034282, -0.14959, 0.050785, 0.16916, -0.0074048, -0.051967, 0.00047591, 0.005103),
    6: (-0.7168, -0.087033, -0.0058109, -0.05242, 0.026423, 0.017786, -0.0052699, -0.0075829, 0.0025964),
    7: (-0.85823, -0.046906, -0.13795, 0.061816, 0.022317, -0.014424, -0.0055949, 0.0042663, -0.00073668),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1261, None),  # 1
    (2.8643, 1.1161, 1.5311),
    (-2.3739, 0.6184, None),
    (-0.6599, 0.6822, 1.5836),
    (-1.1365, 0.1136, None),  # 5
    (1.7287, 0.8598, 1.5311),
    (1.9151, 1.1529, None),
    (INF, 0.4, 1.5168),
    (INF, 0.3393, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6977779B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
