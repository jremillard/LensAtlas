"""US10228534B2/example-10: telephoto lens, 15 elements, 292.52 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 292.52 / 2.9
HALF_FIELD = 4.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (294.571, 10.93, (1.5927, 35.3)),  # 1
    (-427.284, 50.0, None),
    (87.155, 16.09, (1.43387, 95.1)),
    (-250.471, 0.2, None),
    (-248.732, 3.3, (1.85478, 24.8)),  # 5
    (245.249, 0.3, None),
    (57.005, 12.25, (1.43387, 95.1)),
    (208.094, 0.5, None),
    (48.647, 4.5, (1.85478, 24.8)),
    (39.822, 34.21, None),  # 10
    (110.427, 4.43, (1.92286, 18.9)),
    (-234.759, 1.5, (1.91082, 35.3)),
    (45.695, 5.31, None),
    (INF, 16.44, None),  # 14: stop
    (48.513, 6.4, (1.59522, 67.7)),  # 15
    (-47.434, 1.7, (1.72916, 54.7)),
    (-203.76, 1.99, None),
    (118.337, 4.05, (1.84666, 23.9)),
    (-53.903, 1.5, (1.7725, 49.6)),
    (34.01, 3.73, None),  # 20
    (-53.303, 1.5, (1.8061, 40.9)),
    (148.382, 15.17, None),
    (580.743, 4.75, (1.51742, 52.4)),
    (-79.778, 0.2, None),
    (79.802, 10.01, (1.65412, 39.7)),  # 25
    (-47.847, 1.8, (1.92286, 18.9)),
    (-95.313, 60.48, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-10")
lens.surfaces.add(index=0, thickness=INF)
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
