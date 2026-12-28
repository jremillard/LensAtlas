"""US11402621B2/example-1: camera lens, 8 elements, 1 mm, f/4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 21.0
STOP = 10
EPD = 1 / 4.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2092, (1.768, 71.7)),  # 1
    (INF, 0.1673, None),
    (2.1636, 0.251, (2.001, 29.13)),
    (0.7973, 0.2677, None),
    (12.6576, 0.2845, (2.001, 29.13)),  # 5
    (1.2868, 0.1422, None),
    (INF, 0.7613, (2.001, 29.13)),
    (-1.4574, 0.753, (1.5168, 64.13)),
    (-1.2307, 0.8366, None),
    (INF, 0.0293, None),  # 10: stop
    (INF, 1.2884, (1.88299, 40.78)),
    (2.095, 1.1044, (1.51633, 64.05)),
    (-1.4298, 0.1088, None),
    (2.1636, 0.753, (1.5168, 64.2)),
    (-1.521, 0.3849, (2.00069, 25.46)),  # 15
    (-4.594, 0.3598, None),
    (INF, 2.0916, (1.5592, 53.92)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US11402621B2/example-1")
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
