"""US4396256A/embodiment-1: camera lens, 7 elements, 1 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.7816, 0.0882, (1.77279, 49.4)),  # 1
    (4.0776, 0.0176, None),
    (0.4368, 0.1141, (1.6968, 55.6)),
    (1.1353, 0.0176, None),
    (1.968, 0.0765, (1.7847, 26.1)),  # 5
    (-1.4118, 0.0329, (1.7552, 27.5)),
    (0.2781, 0.1388, None),
    (INF, 0.0906, None),  # 8: stop
    (-0.3695, 0.0176, (1.58144, 40.8)),
    (0.9389, 0.1024, (1.74443, 49.4)),  # 10
    (-0.4683, 0.0047, None),
    (1.2471, 0.0565, (1.74443, 49.4)),
    (-3.793, 0.5015, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4396256A/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
