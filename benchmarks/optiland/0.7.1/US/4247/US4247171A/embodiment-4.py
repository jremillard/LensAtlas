"""Camera lens, 7 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.83165, 0.10096, 1.7725),  # 1
    (4.40109, 0.00116, None),
    (0.46114, 0.11126, 1.6935),
    (0.69357, 0.02751, None),
    (1.02753, 0.02965, 1.64769),  # 5
    (0.3104, 0.31735, None),
    (-0.32894, 0.02946, 1.76182),
    (-1.81462, 0.11887, 1.7725),
    (-0.53568, 0.00159, None),
    (-2.17795, 0.0917, 1.7725),  # 10
    (-0.57924, 0.0008, None),
    (2.31356, 0.0554, 1.7725),
    (-5.10137, 0.704643, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4247171A/embodiment-4")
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
