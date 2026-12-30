"""Zoom lens with a focusing layer, tele setting, 3.34 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.0, 0.006752, -0.001847, 0.0006215, -4.721e-05, 0.0, 0.0),
    4: (0.0, 0.0, 0.005516, -0.0008048, 0.0006015, -6.22e-05, 0.0, 0.0),
    5: (0.0, 0.0, 0.01164, 0.001137, -0.0005261, 3.999e-05, 1.651e-05, -5.484e-06),
    8: (0.0, 0.0, 0.003802, 0.004945, 0.001015, 0.0007853, -0.0001202, -0.0001338),
    9: (0.0, 0.05908, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -0.05935, -0.2946, 0.5858, -0.7367, 0.0, 0.0),
    13: (0.0, 0.0, 0.7439, -1.363, 6.505, -10.39, 0.0, 0.0),
    14: (0.0, -0.9661, 1.392, -4.786, 21.18, -29.59, 0.0, 0.0),
    15: (0.0, -0.2265, 0.2368, -2.878, 8.639, -13.07, 0.0, 0.0),
    16: (0.0, 0.0, -0.06562, -1.303, 4.23, -4.684, 0.0, 0.0),
    17: (0.0, 0.0, -1.615, 4.122, -4.36, 2.159, 0.0, 0.0),
    18: (0.0, 0.4483, -0.1897, 0.001987, 0.6048, -0.6845, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.82221, 0.5733523, 1.481),  # 1
    (INF, 0.27, 1.525),
    (INF, 0.06712479, 1.481),
    (-14.27353, 3.220371, None),
    (-3.982425, 0.02, 1.481),  # 5
    (INF, 0.4, 1.525),
    (INF, 0.02, 1.481),
    (3.61866, 0.08948048, None),
    (INF, 0.0711205, 1.43),
    (INF, 0.5, 1.525),  # 10
    (INF, 0.05, None),
    (0.8475955, 0.7265116, 1.37),
    (6.993954, 0.4, 1.62),
    (0.6372614, 0.4784372, 1.37),
    (-4.577195, 0.6867971, 1.62),  # 15
    (-0.9020605, 0.5944188, 1.37),
    (-3.290065, 0.1480326, 1.62),
    (3.024577, 0.6317016, 1.37),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599301B2/z-vga-ll-af-tele")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
