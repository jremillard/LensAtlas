"""Zoom lens, 10 elements, 100 to 153.85 mm, f/4.63 to 7.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d13, d21
    1: (3.51, 16.98, 19.266123),
    2: (5.26, 2.03, 69.193974),
}


def rows(d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (46.2086, 3.74, 1.76715),  # 1
        (74.8365, 4.52, None),
        (-54.8957, 2.63, 1.80501),
        (356.2013, 6.82, None),
        (-315.7873, 4.03, 1.55371),  # 5
        (-90.1703, 0.18, None),
        (51.6415, 1.93, 1.805),
        (30.9629, 0.27, None),
        (33.958, 8.04, 1.57392),
        (-62.9161, d10, None),  # 10
        (INF, 5.08, None),
        (175.2599, 9.35, 1.51408),
        (-433.2712, d13, None),
        (-104.9397, 9.36, 1.52586),
        (-34.8728, 5.16, None),  # 15
        (-34.0584, 4.34, 1.72489),
        (-176.5921, 9.04, None),
        (-37.069, 4.12, 1.76936),
        (-116.534, 0.26, None),
        (-145.8484, 5.94, 1.80501),  # 20
        (-92.0436, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6040948A/table-3")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
