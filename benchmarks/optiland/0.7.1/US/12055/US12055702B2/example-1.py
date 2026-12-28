"""US12055702B2/example-1: wide-angle lens, 7 elements, 1 mm, f/5.42. Optiland 0.7.1.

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
EPD = 1 / 5.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.4151, (1.883, 40.95)),  # 1
    (0.861, 0.3459, None),
    (INF, 0.9685, (1.80518, 25.46)),
    (-1.2578, 0.8185, (1.59522, 67.73)),
    (-1.5718, 0.2591, None),  # 5
    (INF, 0.0484, None),  # 6: stop
    (INF, 0.4151, (1.95375, 32.32)),
    (1.4564, 1.2867, (1.497, 81.61)),
    (-1.4564, 0.1384, None),
    (INF, 0.9685, (2.001, 29.13)),  # 10
    (-1.667, 0.3597, (1.94595, 17.98)),
    (-4.0092, 0.4987, None),
    (INF, 3.0093, (1.5592, 53.92)),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US12055702B2/example-1")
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
