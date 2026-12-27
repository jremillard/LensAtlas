"""US9417441B2/embodiment-3: zoom lens, 12 elements, 15.651 to 32.398 mm, f/2.05 to 2.7. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d9, d12, d15, d20, d25
    1: (15.6513, 2.05066, 27.2453, 22.8988, 10.5758, 8.1819, 10.6518, 1.3221, 12.30565),
    2: (21.0048, 2.25454, None, 10.3141, 13.674, 12.1488, 6.5828, 10.9106, 12.308104),
    3: (32.3975, 2.70347, None, 0.7991, 2.6, 18.0892, 3.3801, 28.762, 12.315225),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-0.26715, -9.64917e-05, -7.52921e-07, 2.05883e-08, -4.28244e-10, 5.59767e-12, -4.55465e-14, 2.1918e-16, -5.66296e-19, 5.89337e-22),
    4: (-0.793009, -9.79704e-05, -9.56834e-07, 3.69768e-08, -9.52954e-10, 1.5704e-11, -1.60416e-13, 9.78728e-16, -3.26243e-18, 4.56484e-21),
    19: (0.0, -1.48796e-05, -1.35579e-07, 8.94213e-10, -6.7859e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, -2.25053e-06, -1.37128e-07, 9.18122e-10, 5.4405e-12, -3.65609e-13, 4.77836e-15, -2.94592e-17, 7.18888e-20, 0.0),
}  # fmt: skip


def rows(d7, d9, d12, d15, d20, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (78.8591, 1.2, (1.54814, 45.8)),  # 1
        (18.387, 1.0156, None),
        (12.3801, 2.6, (1.52996, 55.8)),
        (9.5638, 9.3316, None),
        (-38.7153, 1.0, (1.48749, 70.4)),  # 5
        (34.4318, 4.5541, (1.834, 37.3)),
        (-184.3683, d7, None),
        (77.5429, 3.3702, (1.48749, 70.4)),
        (-66.1055, d9, None),
        (34.8976, 3.8, (1.72916, 54.7)),  # 10
        (-62.4188, 0.8329, (1.64769, 33.8)),
        (414.7079, d12, None),
        (INF, 2.0573, None),  # 13: stop
        (-42.017, 0.7, (1.65412, 39.7)),
        (69.8066, d15, None),  # 15
        (-22.6244, 0.7, (1.72047, 34.7)),
        (48.3121, 4.017, (1.53775, 74.7)),
        (-23.1695, 0.1504, None),
        (100.8835, 6.2865, (1.4965, 81.5)),
        (-26.659, d20, None),  # 20
        (35.914, 4.0, (1.6779, 50.7)),
        (-262.54, 0.7388, None),
        (INF, 15.8, (1.5168, 64.2)),
        (INF, 0.65, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9417441B2/embodiment-3")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
