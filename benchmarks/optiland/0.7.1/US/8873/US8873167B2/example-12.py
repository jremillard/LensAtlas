"""Wide-angle camera lens without ghost images, f/2.4, example 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.35  # no value depends on it

ROWS = [  # radius, thickness, index
    (26.86, 1.8, 1.487),  # 1
    (8.813, 6.761, None),
    (-53.965, 1.4, 1.618),
    (8.745, 6.559, None),
    (20.799, 3.5, 1.806),  # 5
    (-54.422, 6.94, None),
    (INF, 0.302, None),
    (-37.799, 1.75, 1.788),
    (-15.34, 0.1, None),
    (81.215, 4.0, 1.618),  # 10
    (-7.678, 1.0, 1.847),
    (-25.705, 6.139, None),
    (35.226, 3.0, 1.618),
    (-35.226, 9.4, None),
    (INF, 1.0, 1.517),  # 15
    (INF, 1.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-12")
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
