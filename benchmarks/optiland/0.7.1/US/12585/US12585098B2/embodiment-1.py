"""US12585098B2/embodiment-1: microscope objective, 12 elements, 190.11 mm, NA 0.022. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 8.36475

ROWS = [  # radius, thickness, index
    (16.408, 1.904, 1.497),  # 1
    (-185.888, 0.25, None),
    (31.455, 1.616, 1.497),
    (-45.872, 0.724, None),
    (-37.557, 1.0, 1.816),  # 5
    (32.202, 2.141, None),
    (INF, 16.071, None),
    (18.06, 1.0, 1.816),
    (9.643, 0.413, None),
    (9.078, 2.282, 1.6201),  # 10
    (-17.885, 0.577, None),
    (-14.166, 1.0, 1.816),
    (21.012, 28.541, None),
    (-653.789, 1.0, 1.816),
    (91.813, 5.531, None),  # 15
    (-10.968, 1.0, 1.816),
    (89.43, 0.331, None),
    (69.125, 3.458, 1.4378),
    (-22.961, 0.25, None),
    (-34854.075, 1.0, 1.816),  # 20
    (68.065, 0.811, None),
    (114.563, 6.687, 1.5046),
    (-16.448, 0.25, None),
    (-400.0, 3.349, 1.6201),
    (-34.457, 21.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12585098B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
