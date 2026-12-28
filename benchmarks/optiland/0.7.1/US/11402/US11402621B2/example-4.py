"""US11402621B2/example-4: camera lens, 8 elements, 1 mm, f/5.01. Optiland 0.7.1.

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
EPD = 1 / 5.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2255, (1.768, 71.7)),  # 1
    (INF, 0.1804, None),
    (3.5508, 0.2797, (2.001, 29.13)),
    (1.1277, 0.2526, None),
    (5.1061, 0.2797, (2.001, 29.13)),  # 5
    (1.438, 0.1534, None),
    (90.2148, 0.9924, (2.0509, 26.94)),
    (9.0207, 0.7397, (2.001, 29.13)),
    (-1.8043, 0.7217, None),
    (INF, 0.0316, None),  # 10: stop
    (INF, 1.1728, (1.88299, 40.78)),
    (1.6402, 1.3532, (1.5186, 69.89)),
    (-1.3753, 0.0902, None),
    (4.5254, 0.8841, (1.62041, 60.29)),
    (-1.2888, 0.3067, (2.00069, 25.46)),  # 15
    (-2.8152, 0.406, None),
    (INF, 2.3005, (1.5592, 53.92)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US11402621B2/example-4")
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
