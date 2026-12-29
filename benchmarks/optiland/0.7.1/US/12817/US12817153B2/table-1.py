"""US12817153B2/table-1: catadioptric microscope objective, 13 elements, 2 mm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1  # a guess, see lens.md
EPD = 3.4013

ROWS = [  # radius, thickness, index
    (INF, -2.8162, None),  # 1: stop
    (-4.7093, 1.0, 1.499683),
    (-21.8659, 0.5, None),
    (-4.0552, 1.25, 1.499683),
    (-3.5915, 0.3, None),  # 5
    (22.6886, 2.0, 1.499683),
    (-22.0537, 1.5, None),
    (-2.681, 1.25, 1.499683),
    (-5.3725, 1.5, None),
    (-5.0, 1.0, 1.499683),  # 10
    (188.3262, 45.9326, None),
    (-65.1573, -44.9326, "mirror"),
    (-464.8665, 45.871, "mirror"),
    (INF, 16.5059, None),
    (9.2026, -15.3777, "mirror"),  # 15
    (24.0983, 15.3777, "mirror"),
    (INF, 0.75, None),
    (24.3753, 1.5, 1.499683),
    (9.8029, 1.5, None),
    (10.6669, 3.0, 1.499683),  # 20
    (13.7748, 0.3, None),
    (6.556, 3.0, 1.499683),
    (6.9939, 0.3, None),
    (5.1001, 3.0, 1.499683),
    (7.4942, 2.8365, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US12817153B2/table-1")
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
