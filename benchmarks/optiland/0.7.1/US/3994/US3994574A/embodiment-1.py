"""Camera lens, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.1709, 0.1294, 1.6968),  # 1
    (3.8797, 0.0039, None),
    (1.4791, 0.0388, 1.6129),
    (0.3523, 0.1321, None),
    (1.7185, 0.0388, 1.6385),  # 5
    (0.5719, 0.0859, None),
    (0.7735, 0.346, 1.8052),
    (INF, 0.1652, None),
    (INF, 0.1685, 1.7292),
    (-0.8416, 0.0688, 1.8052),  # 10
    (2.2341, 0.0311, None),
    (-2.8951, 0.0826, 1.6968),
    (-0.6002, 0.0039, None),
    (-6.8742, 0.0754, 1.6968),
    (-1.324, 1.4446, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3994574A/embodiment-1")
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
