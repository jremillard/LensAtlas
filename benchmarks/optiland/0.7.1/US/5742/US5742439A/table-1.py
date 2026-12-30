"""Wide-angle lens, 17 elements, 25 mm, f/3.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (50.2529, 8.7, 1.62),  # 1
    (92.0163, 0.05, None),
    (32.0126, 1.0, 1.874),
    (18.6988, 10.51, None),
    (54.5994, 1.5, 1.92286),  # 5
    (21.9437, 4.85, None),
    (62.7726, 1.5, 1.883),
    (23.1902, 5.38, None),
    (-176.8511, 4.15, 1.757),
    (35.9626, 1.92, None),  # 10
    (97.3607, 4.0, 1.92286),
    (-77.8342, 1.18, None),
    (INF, 1.5, 1.52249),
    (INF, 1.18, None),
    (42.2118, 17.87, 1.65016),  # 15
    (-23.54, 0.01, 1.57),
    (-23.53, 2.15, 1.92286),
    (-32.4246, 2.51, None),
    (INF, 1.49, None),
    (78.278, 9.49, 1.883),  # 20
    (12.2789, 0.01, 1.57),
    (12.2811, 7.404, 1.6445),
    (-40.166, 0.5, None),
    (INF, 2.56, None),
    (-45.2866, 4.5, 1.62),  # 25
    (-11.546, 0.01, 1.57),
    (-11.543, 0.74, 1.7185),
    (-29.6646, 0.06, None),
    (26.5153, 3.84, 1.65052),
    (-25.9265, 0.18, None),  # 30
    (-56.0023, 0.96, 1.874),
    (29.9968, 3.25, None),
    (-21.5144, 0.69, 1.883),
    (28.9861, 0.01, 1.57),
    (29.0109, 6.89, 1.497),  # 35
    (-18.0911, 0.25, None),
    (-95.1794, 3.0, 1.497),
    (-31.5296, 47.791, None),  # 38
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5742439A/table-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
