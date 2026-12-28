"""US12055702B2/example-2: wide-angle lens, 7 elements, 1 mm, f/5.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.1
STOP = 6
EPD = 1 / 5.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.415, (1.883, 40.95)),  # 1
    (0.8911, 0.3458, None),
    (INF, 1.0097, (1.80518, 25.46)),
    (-1.6782, 0.7746, (1.95375, 32.32)),
    (-2.0321, 0.2213, None),  # 5
    (INF, 0.0484, None),  # 6: stop
    (INF, 0.4841, (2.001, 29.13)),
    (1.6782, 1.1204, (1.64769, 33.79)),
    (-1.6782, 0.166, None),
    (INF, 0.3596, (1.92286, 20.88)),  # 10
    (2.2972, 0.8714, (1.6968, 55.53)),
    (-2.2972, 0.6128, None),
    (INF, 3.0085, (1.5592, 53.92)),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US12055702B2/example-2")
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
# From surface 12, with the plates and the glass before the image as thickness / index.
out["bf"] = paraxial_focus(build()) / 1.5592 + sum(thickness for _, thickness, _ in ROWS[11:-1])
print(json.dumps(out))
