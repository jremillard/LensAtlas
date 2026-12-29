"""US12817153B2/table-3: catadioptric microscope objective, 14 elements, 4 mm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1  # a guess, see lens.md
EPD = 6.7994

ROWS = [  # radius, thickness, index
    (INF, -11.4599, None),  # 1: stop
    (-27.3275, 1.5, 1.462093),
    (21.7583, 0.3, None),
    (9.798, 2.0, 1.462093),
    (166.5108, 0.3, None),  # 5
    (11.0026, 1.5, 1.462093),
    (5.3258, 1.0, None),
    (9.4444, 2.0, 1.462093),
    (-297.114, 1.0, None),
    (-12.9923, 2.0, 1.462093),  # 10
    (7.5526, 3.5, None),
    (INF, 44.2298, None),
    (-93.4493, 2.0, 1.462093),
    (-100.792, -2.0, "mirror"),
    (-93.4493, -44.2298, None),  # 15
    (117.0665, -2.0, 1.462093),
    (119.3819, 2.0, "mirror"),
    (117.0665, 44.2298, None),
    (INF, 3.0, None),
    (-4.5866, 2.0, 1.462093),  # 20
    (-4.8592, 0.3, None),
    (29.7879, 5.0, 1.462093),
    (25.1555, 3.7361, None),
    (27.5887, 11.1545, 1.462093),
    (10.3315, -11.1545, "mirror"),  # 25
    (27.5887, -3.7361, None),
    (25.1555, -5.0, 1.462093),
    (29.7879, 5.0, "mirror"),
    (25.1555, 3.7361, None),
    (27.5887, 11.1545, 1.462093),  # 30
    (INF, 1.0, 1.462093),
    (59.663, 1.2952, None),
    (68.9668, 2.9583, 1.462093),
    (23.8908, 0.3, None),
    (11.4319, 6.0, 1.462093),  # 35
    (20.2442, 6.7534, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US12817153B2/table-3")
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
out["f"] = abs(value(lens.paraxial.f2()))
out["bf"] = abs(paraxial_focus(lens))
print(json.dumps(out))
