"""US6842298B1/table-3: catadioptric microscope objective, 14 elements, 9.4112 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 1
EPD = 0.47056

ROWS = [  # radius, thickness, index
    (INF, 25.0, None),  # 1: stop
    (33.695296, 4.0, 1.558611),
    (-37.093413, 18.962478, None),
    (-8.620183, 2.0, 1.558611),
    (-10.369405, 0.5, None),  # 5
    (11.074443, 2.0, 1.558611),
    (21.480782, 3.99975, None),
    (78.490827, 5.0, 1.558611),
    (47.787034, 13.247601, None),
    (178.58276, 5.0, 1.558611),  # 10
    (72.427167, 71.003404, None),
    (-73.55544, 5.0, 1.558611),
    (-131.363604, -5.0, "mirror"),
    (-73.55544, -71.003404, None),
    (72.427167, -5.0, 1.558611),  # 15
    (178.58276, -13.247601, None),
    (47.787034, -5.0, 1.558611),
    (78.490827, 5.0, "mirror"),
    (47.787034, 13.247601, None),
    (178.58276, 5.0, 1.558611),  # 20
    (72.427167, 71.003404, None),
    (-73.55544, 5.0, 1.558611),
    (-131.363604, 4.999004, None),
    (-10.2578, 5.565984, 1.558611),
    (-10.504881, 22.77639, None),  # 25
    (13.922164, 2.498855, 1.558611),
    (13.063636, 14.648618, None),
    (176.911005, 4.0, 1.558611),
    (-153.13093, 6.591557, None),
    (71.277073, 4.0, 1.558611),  # 30
    (150.529695, 58.60825, None),
    (158.344855, 7.324261, 1.558611),
    (-105.293511, 0.499719, None),
    (54.468603, 7.222634, 1.558611),
    (330.201607, 0.5, None),  # 35
    (26.746267, 7.815818, 1.558611),
    (46.758643, 0.5, None),
    (13.839957, 8.581743, 1.558611),
    (15.918572, 13.159604, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6842298B1/table-3")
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
