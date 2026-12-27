"""US8098441B2/embodiment-13: camera lens, 5 elements, 1 mm, f/6.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 8.7
STOP = 4
EPD = 1 / 6.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.7278, 0.497, (1.88815, 40.76)),  # 1
    (0.7042, 0.6337, None),
    (14.9842, 0.6213, (1.81078, 40.88)),
    (INF, 0.0124, None),  # 4: stop
    (INF, 1.6521, (1.81078, 40.88)),  # 5
    (-1.4337, 0.0621, None),
    (4.6868, 1.1432, (1.73234, 54.68)),
    (-1.4911, 0.3728, (1.93429, 18.9)),
    (-7.1683, 0.74, None),
    (INF, 1.7, (1.51825, 64.14)),  # 10
    (INF, 0.007412, None),
]

CONICS = {6: -0.36}  # by surface


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US8098441B2/embodiment-13")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        extra = {}
        if i in CONICS:
            extra = {"conic": CONICS[i]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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


lens = build(distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build()) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
print(json.dumps(out))
