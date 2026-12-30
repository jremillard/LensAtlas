"""Macro lens, f/2.8, 12 elements, to life size, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d13, d18, d22
    1: (INF, 1.38246, 12.98057, 17.15679, 0.93291, 44.82858),
    2: (108.352, 4.371874, 9.991211, 8.413058, 9.142834, 45.3624),
    3: (51.87, 9.029904, 5.333271, 0.858992, 17.26707, 44.79237),
}


def rows(d7, d12, d13, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (110.9556, 1.99187, 1.612716),  # 1
        (23.39728, 8.75644, None),
        (101.97027, 4.0, 1.804398),
        (-72.34949, 0.68904, None),
        (33.83231, 5.1559, 1.651597),  # 5
        (-46.82644, 1.8495, 1.84666),
        (-9245.25134, d7, None),
        (-179.79613, 1.36572, 1.882997),
        (32.27252, 4.1531, None),
        (-32.62375, 2.0, 1.639999),  # 10
        (34.19271, 7.06762, 1.834807),
        (-29.04183, d12, None),
        (INF, d13, None),
        (306.99026, 3.52797, 1.603112),
        (-45.2244, 0.45673, None),  # 15
        (41.7108, 5.18931, 1.563839),
        (-41.78514, 1.17942, 1.84666),
        (1196.39387, d18, None),
        (235.02405, 1.1846, 1.772499),
        (24.53977, 1.23699, None),  # 20
        (25.46594, 3.37421, 1.761821),
        (38.5115, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6891684B2/embodiment-4")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
