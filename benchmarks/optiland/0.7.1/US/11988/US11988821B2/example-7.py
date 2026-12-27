"""US11988821B2/example-7: zoom lens, 28 elements, 22.004 to 44.008 mm, f/2.75 to 2.72. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, d18, d28, d34
    1: (22.004, 2.75, 1.96, 20.764, 19.131),
    2: (44.008, 2.72, 38.332, 1.476, 2.047),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 5.7238432e-06, -5.1277326e-09, 4.9660384e-12, -3.3668015e-15, 2.087644e-18, -1.882309e-21, 1.6112252e-24, -7.59024e-28, 1.406665e-31),
    3: (0.0, -4.6198739e-06, 1.4483466e-09, -7.3701293e-12, 5.7367897e-14, -2.3489349e-16, 5.4055227e-19, -7.1422351e-22, 5.0657275e-25, -1.4940841e-28),
    13: (0.0, 9.1183306e-07, -1.1779856e-09, 6.9277528e-12, -2.0750367e-14, 3.6808394e-17, -3.9494407e-20, 2.466082e-23, -7.9376516e-27, 9.2170309e-31),
    30: (0.0, -2.359092e-07, -1.5322076e-09, 1.6149535e-11, -4.9431664e-14, -2.031819e-16, 2.4074246e-18, -8.9758402e-21, 1.5525216e-23, -1.040868e-26),
}  # fmt: skip


def rows(d18, d28, d34):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (213.22722, 2.4, (1.801, 34.97)),  # 1
        (32.38162, 14.501, None),
        (47.77127, 2.4, (1.90366, 31.31)),
        (37.99748, 12.345, None),
        (-342.6776, 1.65, (1.902, 25.26)),  # 5
        (147.04047, 7.571, None),
        (-64.46012, 1.66, (1.48749, 70.24)),
        (122.37555, 5.688, (1.84666, 23.78)),
        (-264.43174, 0.12, None),
        (137.24525, 5.361, (1.738, 32.33)),  # 10
        (-377.06968, 1.482, None),
        (437.40104, 6.535, (1.497, 81.54)),
        (-100.32467, 16.843, None),
        (121.66702, 1.74, (1.84666, 23.78)),
        (57.30909, 13.179, (1.437, 95.1)),  # 15
        (-86.34256, 1.357, None),
        (344.98841, 7.044, (1.53775, 74.7)),
        (-80.6119, d18, None),
        (110.94685, 1.0, (1.52841, 76.45)),
        (29.02243, 4.996, None),  # 20
        (-378.22005, 1.0, (1.738, 32.33)),
        (65.38026, 0.147, None),
        (45.37352, 4.188, (1.78472, 25.68)),
        (-325.17629, 1.0, (1.804, 46.53)),
        (341.21154, 3.095, None),  # 25
        (-43.34901, 1.0, (1.816, 46.62)),
        (200.70774, 3.955, (1.68893, 31.07)),
        (-133.188, d28, None),
        (INF, 3.197, None),  # 29: stop
        (92.54139, 7.0, (1.72916, 54.68)),  # 30
        (-60.48815, 1.638, None),
        (-96.22963, 5.778, (1.52841, 76.45)),
        (-30.41757, 0.9, (1.741, 52.64)),
        (-154.93481, d34, None),
        (177.04444, 4.928, (1.58267, 46.48)),  # 35
        (-167.13628, 10.532, None),
        (49.15818, 1.26, (1.51742, 52.43)),
        (29.24621, 10.825, (1.53775, 74.7)),
        (-121.01266, 0.5, None),
        (73.29454, 5.606, (1.53775, 74.7)),  # 40
        (-81.30586, 1.17, (1.90043, 37.37)),
        (38.60561, 2.127, None),
        (55.42481, 10.01, (1.53775, 74.7)),
        (-31.94384, 1.0, (1.834, 37.17)),
        (-433.83533, 1.161, None),  # 45
        (147.37371, 1.1, (1.95375, 32.32)),
        (28.61799, 8.563, (1.6727, 32.1)),
        (-149.68039, 2.0, None),
        (INF, 2.62, (1.5168, 64.2)),
        (INF, 34.875, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11988821B2/example-7")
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
