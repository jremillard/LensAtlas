"""US7646533B2/table-3: catadioptric microscope objective, 12 elements, 3.9999 mm, NA 0.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1  # not given here
EPD = 7.7599

ROWS = [  # radius, thickness, index
    (35.572, 2.5, 1.499683),  # 1
    (-42.996, 0.1, None),
    (22.702, 1.25, 1.499683),
    (6.601, 2.5, None),
    (22.179, 1.25, 1.499683),  # 5
    (9.777, 4.529, None),
    (12.902, 3.0, 1.499683),
    (-166.609, 0.1, None),
    (9.209, 2.75, 1.499683),
    (19.323, 0.1, None),  # 10
    (6.418, 3.0, 1.499683),
    (9.66, 1.095, None),
    (9.92, 1.249, 1.499683),
    (3.831, 4.074, None),
    (9.999, 3.464, 1.499683),  # 15
    (-5.505, 0.1, None),
    (6.407, 2.0, 1.499683),
    (130.998, 2.0, None),
    (INF, 1.903, None),
    (INF, 6.651, None),  # 20
    (1145.4, 1.5, 1.499683),
    (41.017, 1.657, None),
    (28.492, 3.353, 1.499683),
    (INF, -3.353, "mirror"),
    (28.492, -1.657, None),  # 25
    (41.017, -1.5, 1.499683),
    (1145.4, -6.651, None),
    (16.492, 6.651, "mirror"),
    (1145.4, 1.5, 1.499683),
    (41.017, 1.657, None),  # 30
    (28.492, 3.353, 1.499683),
    (INF, 0.3, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7646533B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        if index == "mirror":
            material = "mirror"
        else:
            material = IdealMaterial(index) if index else "air"
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=material,
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(paraxial_focus(lens))
print(json.dumps(out))
