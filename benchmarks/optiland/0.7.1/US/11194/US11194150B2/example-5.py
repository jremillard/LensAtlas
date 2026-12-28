"""US11194150B2/example-5: wide-angle lens, 5 elements, 0.679 mm, f/4.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 8.0
STOP = 3
EPD = 0.679 / 4.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.3732, (1.883, 40.76)),  # 1
    (0.58, 0.493, None),
    (INF, 0.0, None),  # 3: stop
    (16.397, 1.0456, (1.834, 37.17)),
    (-1.304, 0.1, None),  # 5
    (-10.425, 0.4543, (1.6516, 58.54)),
    (-1.382, 0.1, None),
    (2.087, 0.7079, (1.497, 81.54)),
    (-0.953, 0.25, (1.95906, 17.47)),
    (-3.342, 0.4343, None),  # 10
    (INF, 0.7, (2.001, 29.13)),
    (INF, 0.35, (1.51633, 64.06)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US11194150B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build()) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[9:-1])
)
print(json.dumps(out))
