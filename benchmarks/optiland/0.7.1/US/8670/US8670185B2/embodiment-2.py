"""US8670185B2/embodiment-2: zoom lens, 26 elements, 30 to 300 mm, f/2.8 to 3.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d17, d25, d28, d50
    1: (30.0, 2.8, 27.4, 0.7, 107.08, 6.05, 45.49638),
    2: (60.0, 2.8, 14.53, 47.08, 50.44, 16.31, 45.501292),
    3: (90.0, 2.8, 9.8, 66.85, 26.54, 20.43, 45.505476),
    4: (120.0, 2.8, 7.38, 78.43, 14.05, 21.35, 45.477394),
    5: (300.0, 3.59, 2.97, 104.4, 6.88, 2.55, 45.373739),
}

ASPHERES = {  # surface: K, A4, A5, ... A12
    9: (-0.566068, 1.51067e-08, 0.0, -3.75472e-13, 0.0, -2.28484e-17, 0.0, 6.24661e-21, 0.0, 2.42363e-24),
    18: (0.311849, 6.9132e-07, 0.0, 2.21769e-10, 0.0, -3.87899e-12, 2.74177e-13, -4.65629e-15, 0.0, 6.08638e-19),
}  # fmt: skip


def rows(d17, d25, d28, d50):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (-583.706, 6.99, (1.51633, 64.1)),  # 1
        (-302.329, 24.84, None),
        (-311.056, 3.3, (1.7725, 49.6)),
        (151.251, 10.36, (1.80809, 22.8)),
        (601.269, 15.14, None),  # 5
        (-279.478, 3.2, (1.883, 40.8)),
        (-1295.913, 1.5, None),
        (343.747, 14.61, (1.60311, 60.6)),
        (-225.217, 0.2, None),
        (248.998, 3.0, (2.00069, 25.5)),  # 10
        (119.891, 1.2, None),
        (121.781, 14.19, (1.43387, 95.1)),
        (-1565.731, 0.2, None),
        (162.683, 11.33, (1.43387, 95.1)),
        (-1246.319, 0.2, None),  # 15
        (130.686, 9.58, (1.5924, 68.3)),
        (1286.637, d17, None),
        (252.754, 1.5, (1.816, 46.6)),
        (30.696, 9.82, None),
        (-46.564, 1.3, (1.618, 63.3)),  # 20
        (160.927, 0.15, None),
        (66.516, 9.66, (1.72047, 34.7)),
        (-44.329, 0.97, None),
        (-36.785, 1.3, (1.618, 63.3)),
        (-175.868, d25, None),  # 25
        (-78.826, 1.5, (1.788, 47.4)),
        (174.967, 4.0, (1.80809, 22.8)),
        (-400.996, d28, None),
        (INF, 2.0, None),  # 29: stop
        (227.851, 6.0, (1.62041, 60.3)),  # 30
        (-85.865, 0.2, None),
        (163.304, 5.0, (1.62041, 60.3)),
        (-232.045, 0.2, None),
        (153.704, 8.0, (1.497, 81.5)),
        (-67.267, 1.5, (2.00069, 25.5)),  # 35
        (779.316, 0.15, None),
        (47.133, 7.0, (1.618, 63.3)),
        (418.656, 31.11, None),
        (-2183.154, 1.0, (1.90366, 31.3)),
        (35.989, 0.92, None),  # 40
        (41.236, 4.5, (1.92286, 18.9)),
        (-164.315, 11.15, None),
        (-39.958, 1.0, (2.0033, 28.3)),
        (66.149, 2.55, None),
        (-372.241, 3.5, (1.51633, 64.1)),  # 45
        (-54.308, 0.15, None),
        (82.898, 5.0, (1.51633, 64.1)),
        (-105.535, 5.0, None),
        (114.638, 4.5, (1.48749, 70.2)),
        (-97.659, d50, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8670185B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
