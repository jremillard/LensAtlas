"""Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 50.0  # of the object

POSITIONS = {  # d1, d7, d15, d21, d37
    1: (42.96, 105.48, 3.0, 2.679, 0.00568174),
    2: (38.372, 70.527, 40.551, 4.67, 0.00723658),
    3: (47.817, 33.769, 66.211, 6.322, 0.01061802),
}


def rows(d1, d7, d15, d21, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (53.6678, 7.85, 1.48915),
        (INF, 0.3, None),
        (74.4381, 6.0, 1.61639),
        (34.5362, 8.043, None),  # 5
        (39.1043, 4.857, 1.43985),
        (52.1576, d7, None),
        (149.054, 6.0, 1.61639),
        (50.6084, 6.908, None),
        (78.4447, 9.096, 1.43985),  # 10
        (-67.1214, 1.239, None),
        (-55.5198, 7.0, 1.61639),
        (-130.4767, 17.549, None),
        (526.4312, 10.495, 1.43985),
        (-60.7655, d15, None),  # 15
        (42.8799, 4.607, 1.69417),
        (241.5957, 0.3, None),
        (24.0062, 9.266, 1.72538),
        (20.063, 1.423, None),
        (37.0493, 2.0, 1.72538),  # 20
        (16.8163, d21, None),
        (INF, 3.685, None),
        (-27.7248, 2.0, 1.61669),
        (25.1231, 5.991, 1.48915),
        (-18.8837, 4.943, None),  # 25
        (-14.1386, 0.553, 1.61639),
        (103.4372, 4.61, None),
        (946.2142, 8.426, 1.43985),
        (-18.1453, 0.3, None),
        (79.1515, 7.21, 1.43985),  # 30
        (-65.2376, 5.64, None),
        (63.029, 6.581, 1.43985),
        (-291.4522, 19.405, None),
        (INF, 33.0, 1.61173),
        (INF, 13.2, 1.51825),  # 35
        (INF, 0.5, None),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6775071B1/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["m_1"] = magnification(lens)
out["image"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = magnification(lens)
print(json.dumps(out))
