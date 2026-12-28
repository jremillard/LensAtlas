"""US11402621B2/example-5: camera lens, 7 elements, 1 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 23.0
STOP = 10
EPD = 1 / 5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2259, (1.768, 71.7)),  # 1
    (INF, 0.1807, None),
    (2.337, 0.2802, (2.001, 29.13)),
    (0.9534, 0.3207, None),
    (11.7999, 0.2711, (2.001, 29.13)),  # 5
    (1.718, 0.1356, None),
    (INF, 1.0754, (1.90265, 35.72)),
    (-1.1297, 1.0031, (1.5186, 69.89)),
    (-3.6682, 0.6145, None),
    (INF, 0.0316, None),  # 10: stop
    (INF, 2.7383, (1.43875, 94.66)),
    (-1.718, 0.1807, None),
    (2.6551, 0.8856, (1.62041, 60.29)),
    (-1.643, 0.3253, (2.00069, 25.46)),
    (-5.9447, 0.4699, None),  # 15
    (INF, 2.2141, (1.5592, 53.92)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US11402621B2/example-5")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build()) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
