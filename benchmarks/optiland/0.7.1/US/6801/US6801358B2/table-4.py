"""US6801358B2/table-4: catadioptric microscope objective, 15 elements, 10.71 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 1
EPD = 0.53552

ROWS = [  # radius, thickness, index
    (INF, 25.0, None),  # 1: stop
    (-228.09, 4.0, 1.558611),
    (-26.271, 34.743, None),
    (27.34, 2.5, 1.558611),
    (78.838, 10.0, None),  # 5
    (INF, 0.0, "mirror"),
    (INF, -75.368, None),
    (332.074, -6.0, 1.558611),
    (75.615, -84.484, None),
    (53.058, -7.0, 1.558611),  # 10
    (129.105, -12.0, None),
    (40.981, -7.0, 1.558611),
    (128.091, -7.48, None),
    (69.614, 7.48, "mirror"),
    (128.091, 7.0, 1.558611),  # 15
    (40.981, 12.0, None),
    (129.105, 7.0, 1.558611),
    (53.058, 84.484, None),
    (75.615, 6.0, 1.558611),
    (332.074, 75.368, None),  # 20
    (INF, 39.173, None),
    (24.018, 15.0, 1.558611),
    (26.501, 24.354, None),
    (-15.238, 13.419, 1.558611),
    (-26.901, 1.0, None),  # 25
    (355.973, 7.0, 1.558611),
    (-56.508, 110.232, None),
    (58.858, 10.0, 1.558611),
    (1338.307, 6.0469, None),
    (-54.89, 10.0, 1.558611),  # 30
    (-72.556, 26.319, None),
    (-308.917, 6.5, 1.558611),
    (-95.467, 1.0, None),
    (34.0794, 8.0, 1.558611),
    (110.3, 1.0, None),  # 35
    (16.407, 9.697, 1.558611),
    (29.683, 11.927, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6801358B2/table-4")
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
