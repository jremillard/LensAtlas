"""US11402621B2/example-7: camera lens, 7 elements, 1 mm, f/4.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 26.0
STOP = 10
EPD = 1 / 4.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2593, (1.768, 71.7)),  # 1
    (INF, 0.2074, None),
    (3.3095, 0.3111, (2.001, 29.13)),
    (1.06, 0.3319, None),
    (9.9078, 0.3111, (2.001, 29.13)),  # 5
    (2.5337, 0.1348, None),
    (INF, 1.1409, (2.001, 29.13)),
    (-1.2964, 1.2239, (1.58144, 40.75)),
    (-10.4357, 0.4563, None),
    (INF, 0.0363, None),  # 10: stop
    (INF, 3.1114, (1.58913, 61.13)),
    (-2.1199, 0.1037, None),
    (2.9662, 0.8401, (1.5186, 69.89)),
    (-1.7227, 0.4978, (1.92286, 20.88)),
    (-3.7047, 0.4024, None),  # 15
    (INF, 2.541, (1.5592, 53.92)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US11402621B2/example-7")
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
