"""US11061212B2/embodiment-9: zoom lens, 31 elements, 6.5 to 208 mm, f/1.49 to 2.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d17, d19, d24, d30, d35
    1: (6.5, 1.49, 40.24, 3.0, 12.47, 210.92, 1.0, 3.62),
    2: (35.0, 1.5, 8.93, 89.95, 11.13, 52.56, 43.4, 33.98),
    3: (208.0, 2.35, 1.51, 211.0, 9.27, 3.0, 6.74, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, 5.98074e-07, -2.72683e-10, 2.48726e-13, -1.96454e-16, 3.48792e-20),
    34: (0.0, -5.07951e-08, -2.60772e-10, 6.60695e-13, -6.97143e-16, 2.61525e-19),
}  # fmt: skip


def rows(d17, d19, d24, d30, d35):
    """Surfaces 1 to 58: radius, thickness, (index, Abbe number)."""
    return [
        (1108.609, 4.7, (1.7725, 49.6)),  # 1
        (180.566, 36.35, None),
        (-290.377, 4.5, (1.55, 56.8)),
        (316.732, 0.15, None),
        (274.011, 9.28, (1.71736, 29.5)),  # 5
        (592.672, 9.33, None),
        (-2624.035, 14.0, (1.497, 81.5)),
        (-258.689, 0.2, None),
        (2928.996, 4.4, (1.80518, 25.4)),
        (308.117, 15.0, (1.497, 81.5)),  # 10
        (-565.489, 42.16, None),
        (473.488, 17.08, (1.497, 81.5)),
        (-296.176, 0.15, None),
        (328.8, 12.43, (1.43875, 94.9)),
        (-924.096, 0.15, None),  # 15
        (310.978, 8.64, (1.59522, 67.7)),
        (1546.906, d17, None),
        (557.32, 1.5, (1.7725, 49.6)),
        (44.753, d19, None),
        (200.951, 1.5, (1.72916, 54.7)),  # 20
        (36.419, 10.46, (1.84666, 23.8)),
        (150.211, 6.11, None),
        (-88.791, 1.5, (1.7725, 49.6)),
        (-5588.22, d24, None),
        (5406.3, 6.25, (1.62041, 60.3)),  # 25
        (-128.657, 0.15, None),
        (155.385, 11.11, (1.48749, 70.2)),
        (-76.102, 0.09, None),
        (-81.121, 1.6, (1.80518, 25.4)),
        (-191.018, d30, None),  # 30
        (134.313, 1.6, (1.80518, 25.4)),
        (70.723, 9.3, (1.48749, 70.2)),
        (-576.656, 0.15, None),
        (90.119, 7.65, (1.62041, 60.3)),
        (-557.289, d35, None),  # 35
        (INF, 2.98, None),  # 36: stop
        (-110.163, 1.4, (1.788, 47.4)),
        (17.712, 7.31, (1.85478, 24.8)),
        (222.698, 1.4, (1.788, 47.4)),
        (108.54, 5.93, None),  # 40
        (-32.406, 19.74, (1.7725, 49.6)),
        (110.04, 8.4, None),
        (-63.052, 1.5, (1.53775, 74.7)),
        (51005.999, 6.8, (1.64, 60.1)),
        (-35.174, 3.0, None),  # 45
        (262.676, 1.5, (2.001, 29.1)),
        (43.269, 8.21, (1.51633, 64.1)),
        (-110.818, 0.2, None),
        (97.578, 7.0, (1.497, 81.5)),
        (-70.108, 0.2, None),  # 50
        (47.461, 9.23, (1.43875, 94.9)),
        (-62.8, 1.0, None),
        (-124.668, 1.5, (2.00069, 25.5)),
        (76.247, 5.0, (1.85896, 22.7)),
        (-168.604, 8.0, None),  # 55
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 10.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061212B2/embodiment-9")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
