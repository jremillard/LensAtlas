"""US12055702B2/example-7: wide-angle lens, 7 elements, 1 mm, f/5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 9.7
STOP = 6
EPD = 1 / 5.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.3324, (1.72574, 55.21)),  # 1
    (0.8693, 0.3524, None),
    (6.9422, 0.4255, (2, 28)),
    (1.2088, 0.9839, (1.79711, 25.14)),
    (-10.494, 0.2792, None),  # 5
    (INF, 0.113, None),  # 6: stop
    (-10.2233, 0.9573, (1.77521, 50.48)),
    (-1.3297, 0.3058, (1.42, 70)),
    (-1.8995, 0.133, None),
    (3.5391, 0.8244, (1.6284, 60.25)),  # 10
    (-1.6416, 0.3058, (1.99999, 19.62)),
    (-3.5769, 0.4243, None),
    (INF, 2.892, (1.5592, 53.92)),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance=INF):
    lens = Optic("US12055702B2/example-7")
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
