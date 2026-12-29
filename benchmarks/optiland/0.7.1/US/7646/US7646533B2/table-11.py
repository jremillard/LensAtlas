"""US7646533B2/table-11: catadioptric microscope objective, 12 elements, 5.0577 mm, NA 0.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 11
EPD = 9.812

ROWS = [  # radius, thickness, index
    (27.479, 1.563, 1.499683),  # 1
    (9.002, 2.5, None),
    (36.861, 2.5, 1.499683),
    (-75.288, 0.125, None),
    (25.832, 2.813, 1.499683),  # 5
    (1469.98, 0.125, None),
    (7.763, 1.874, 1.499683),
    (6.48, 5.516, None),
    (-10.611, 2.801, 1.499683),
    (-9.389, 0.448, None),  # 10
    (INF, 0.417, None),  # 11: stop
    (139.617, 9.574, 1.499683),
    (-17.917, 0.625, None),
    (-22.937, 2.5, 1.499683),
    (-13.655, 0.125, None),  # 15
    (-26.113, 2.5, 1.499683),
    (-13.608, 0.125, None),
    (9.138, 3.125, 1.499683),
    (-173.251, 2.499, None),
    (INF, 11.598, None),  # 20
    (-166.466, 2.813, 1.499683),
    (-172.097, 1.316, None),
    (112.593, 4.359, 1.499683),
    (INF, -4.359, "mirror"),
    (112.593, -1.316, None),  # 25
    (-172.097, -2.813, 1.499683),
    (-166.466, -11.598, None),
    (23.807, 11.598, "mirror"),
    (-166.466, 2.813, 1.499683),
    (-172.097, 1.316, None),  # 30
    (112.593, 4.359, 1.499683),
    (INF, 0.375, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7646533B2/table-11")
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
