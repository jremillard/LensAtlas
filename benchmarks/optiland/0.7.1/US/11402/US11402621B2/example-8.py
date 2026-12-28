"""US11402621B2/example-8: camera lens, 7 elements, 1 mm, f/4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 22.0
STOP = 10
EPD = 1 / 4.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2244, (1.765, 10)),  # 1
    (INF, 0.1795, None),
    (4.9371, 0.2783, (2.001, 29.13)),
    (1.122, 0.3142, None),
    (4.5071, 0.3591, (2.0509, 26.94)),  # 5
    (1.7988, 0.1356, None),
    (INF, 1.167, (1.90265, 35.72)),
    (-1.122, 1.0862, (1.5186, 69.89)),
    (-4.7381, 0.7609, None),
    (INF, 0.0314, None),  # 10: stop
    (INF, 2.6032, (1.43875, 94.66)),
    (-2.0122, 0.2693, None),
    (2.6006, 0.3321, (2.00069, 25.46)),
    (1.2823, 0.8887, (1.62041, 60.29)),
    (-5.1132, 0.5932, None),  # 15
    (INF, 2.1992, (1.5592, 53.92)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US11402621B2/example-8")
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
