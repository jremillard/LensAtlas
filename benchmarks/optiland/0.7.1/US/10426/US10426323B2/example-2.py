"""US10426323B2/example-2: wide-angle lens, 3 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 8.47
STOP = 5
EPD = 1 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.318, (1.883, 40.8)),  # 1
    (INF, 0.133, None),
    (-0.847, 1.152, (1.90043, 37.4)),
    (-1.647, 0.0, None),
    (INF, 0.318, None),  # 5: stop
    (1.364, 1.069, (1.7725, 49.6)),
    (-1.228, 0.318, (1.95906, 17.5)),
    (-2.761, 0.212, None),
    (INF, 0.212, (1.51633, 64.1)),
    (INF, 0.302, None),  # 10
    (INF, 0.847, (1.51633, 64.1)),
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US10426323B2/example-2")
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(build()) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
)
print(json.dumps(out))
