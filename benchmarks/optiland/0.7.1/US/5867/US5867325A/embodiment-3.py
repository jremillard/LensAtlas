"""Wide-angle zoom lens for a compact camera, 9 elements, 28.805 to 80.6363 mm, f/3.6 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d18
    1: (19.238, 9.5159, 15.8915),
    2: (10.5111, 6.3618, 30.0264),
    3: (1.92, 4.101, 58.558),
}


def rows(d4, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (158.6153, 1.408, 1.79668),  # 1
        (16.5253, 5.288, None),
        (20.832, 3.84, 1.80458),
        (32.821, d4, None),
        (36.8162, 3.456, 1.56883),  # 5
        (-67.7923, 2.56, None),
        (12.8474, 3.072, 1.6228),
        (44.9067, 0.896, None),
        (-106.2553, 1.024, 1.80458),
        (14.5488, 0.896, None),  # 10
        (26.1364, 3.968, 1.58144),
        (-12.1979, 1.28, 1.79668),
        (-21.2128, 0.64, None),
        (INF, d14, None),
        (-43.2743, 2.56, 1.64831),  # 15
        (-17.4168, 3.956, None),
        (-12.0751, 1.536, 1.77279),
        (-54.0782, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5867325A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
