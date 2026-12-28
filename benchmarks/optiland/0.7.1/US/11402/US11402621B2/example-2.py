"""US11402621B2/example-2: camera lens, 8 elements, 1 mm, f/5.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 25.0
STOP = 10
EPD = 1 / 5.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.247, (1.768, 71.7)),  # 1
    (INF, 0.1976, None),
    (2.7169, 0.2964, (2.0509, 26.94)),
    (1.2053, 0.3557, None),
    (-99.9066, 0.2964, (2.001, 29.13)),  # 5
    (2.0945, 0.1482, None),
    (-99.9066, 1.1954, (2.001, 29.13)),
    (-1.2883, 1.1954, (1.58144, 40.75)),
    (-4.8143, 0.988, None),
    (INF, 0.0346, None),  # 10: stop
    (INF, 2.0056, (1.51633, 64.05)),
    (-1.641, 1.0373, (1.92286, 20.88)),
    (-1.8781, 0.0988, None),
    (2.4136, 0.8003, (1.5168, 69.89)),
    (-1.641, 0.4742, (1.92286, 20.88)),  # 15
    (-7.7416, 0.4564, None),
    (INF, 2.4205, (1.5592, 53.92)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US11402621B2/example-2")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build()) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
