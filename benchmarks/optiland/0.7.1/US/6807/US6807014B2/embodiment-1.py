"""Zoom photo system for a microscope, 45 to 900 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d12, d18
    1: (155.234, 0.737, 3.741, 5.455),
    2: (35.584, 76.891, 41.95, 10.746),
    3: (25.868, 113.022, 0.978, 25.311),
}


def rows(d6, d9, d12, d18):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (INF, 169.0, None),  # 1
        (67.1869, 7.547, 1.48749),
        (-45.9402, 2.72, 1.834),
        (-141.2135, 0.3, None),
        (387.4084, 4.51, 1.48749),  # 5
        (-97.1714, d6, None),
        (208.2334, 3.52, 1.6779),
        (26.2944, 2.52, 1.62004),
        (57.7801, d9, None),
        (584.6562, 1.4571, 1.7495),  # 10
        (92.5746, 1.8738, 1.741),
        (-38.032, d12, None),
        (INF, 1.5, None),
        (8.2077, 0.826, 1.834),
        (5.3328, 2.2337, 1.497),  # 15
        (95.6866, 0.1, None),
        (26.168, 1.67, 1.497),
        (-35.0969, d18, None),
        (-22.1168, 1.3365, 1.72916),
        (5.2959, 1.7985, 1.7552),  # 20
        (5.2442, 1.6793, None),
        (-14.0659, 1.663, 1.834),
        (9.1381, 3.0653, 1.51633),
        (-19.9171, 0.3573, None),
        (64.6264, 4.1578, 1.755),  # 25
        (-9.2262, 24.9897, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6807014B2/embodiment-1")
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
