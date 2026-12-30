"""Camera lens, 8 elements, 28.7 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (38.57, 2.435, 1.5168),  # 1
    (19.187, 8.508, None),
    (-118.121, 4.797, 1.7995),
    (-53.498, 4.0, None),
    (18.556, 2.18, 1.5831),  # 5
    (12.336, 10.615, None),
    (50.12, 2.159, 1.8306),
    (-160.5232, 2.581, None),
    (-22.59, 10.883, 1.76),
    (-21.05, 0.135, None),  # 10
    (51.8954, 3.257, 1.8467),
    (26.298, 2.239, None),
    (77.064, 7.0, 1.8042),
    (-18.57, 1.5, 1.8052),
    (-51.214, 39.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4099849A/table-ii")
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
