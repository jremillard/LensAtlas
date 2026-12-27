"""US12645059B2/example-17: zoom lens, 13 elements, 17.458 to 34.916 mm, f/4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d4, d7, d13, d17, d25
    1: (17.458, 4.09, 19.458, 7.572, 2.034, 0.476, 9.35),
    2: (25.787, 4.09, 10.76, 6.847, 4.189, 0.091, 17.004),
    3: (34.916, 4.09, 9.26, 0.293, 5.946, 0.372, 23.02),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-17.382494, 5.19113e-05, -1.9918278e-07, 6.6692993e-10, -1.1957382e-12, 8.3676163e-16, 0.0, 0.0),
    4: (-0.87013274, 5.6379457e-05, -8.6780997e-08, 2.2405873e-11, 2.7719699e-12, -6.8747257e-15, 0.0, 0.0),
    14: (0.0, -1.0165133e-04, -3.5165575e-07, -1.951949e-11, -9.3308666e-11, 8.1434768e-13, 0.0, 0.0),
    15: (0.0, -3.484175e-05, -9.3868369e-08, 1.3567529e-09, -5.5417309e-11, 6.3210387e-13, 0.0, 0.0),
    20: (0.0, -3.1705697e-06, 5.7045455e-08, 3.2941508e-10, -3.3326125e-12, 1.8743488e-16, 3.6097124e-16, -2.2405974e-18),
    21: (0.0, 4.7581627e-06, 2.8798346e-08, 3.5494761e-10, -1.372796e-12, -1.2372923e-14, 4.8251101e-16, -2.7693429e-18),
}  # fmt: skip


def rows(d4, d7, d13, d17, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (36.99776, 1.02, (1.82941, 46.05)),  # 1
        (19.03929, 5.418, None),
        (55.94377, 1.75, (1.82991, 46)),
        (19.23079, d4, None),
        (-25.90483, 1.1, (1.51602, 62.11)),  # 5
        (75.20017, 3.555, (1.90366, 31.34)),
        (-47.28956, d7, None),
        (24.96021, 2.29, (1.6393, 44.87)),
        (75.46798, 13.667, None),
        (17.58103, 0.8, (1.83164, 45.82)),  # 10
        (11.9506, 4.934, (1.53775, 74.7)),
        (-56.11337, 1.0, None),
        (INF, d13, None),  # 13: stop
        (979.95384, 2.0, (2, 22.22)),
        (30.7381, 0.266, None),  # 15
        (26.3697, 6.627, (1.497, 81.54)),
        (-12.9162, d17, None),
        (-27.90914, 2.157, (2, 22.76)),
        (42.83071, 2.371, None),
        (42.83071, 5.576, (2.00178, 19.32)),  # 20
        (-20.18573, 1.48, None),
        (-17.77054, 1.0, (1.9107, 37.73)),
        (38.19506, 5.775, None),
        (52.24078, 3.285, (1.51742, 52.43)),
        (283.19447, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12645059B2/example-17")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
