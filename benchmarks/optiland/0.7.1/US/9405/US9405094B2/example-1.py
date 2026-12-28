"""US9405094B2/example-1: telephoto lens, 18 elements, 776 mm, f/5.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 776 / 5.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (1200.3704, 5.0, (1.5168, 63.88)),  # 1
    (1199.7897, 1.0, None),
    (215.4374, 18.3, (1.433852, 95.25)),
    (-1324.2666, 0.1, None),
    (244.5972, 18.0, (1.433852, 95.25)),  # 5
    (-748.5547, 2.141, None),
    (-718.5285, 7.9, (1.713, 53.96)),
    (565.0626, 105.348, None),
    (141.6097, 6.9, (1.713, 53.96)),
    (75.5451, 16.0, (1.49782, 82.57)),  # 10
    (423.0596, 71.0, None),
    (2495.6575, 3.5, (1.83481, 42.73)),
    (119.7469, 2.748, None),
    (-436.7564, 5.0, (1.80518, 25.45)),
    (-82.4254, 3.5, (1.71999, 50.27)),  # 15
    (229.8391, 24.66, None),
    (INF, 4.0, None),  # 17: stop
    (133.373, 8.0, (1.54814, 45.51)),
    (-107.8682, 3.5, (1.902, 25.27)),
    (26354.143, 0.705, None),  # 20
    (99.0798, 6.5, (1.51742, 52.2)),
    (-420.225, 65.264, None),
    (INF, 5.0, None),
    (118.6329, 5.5, (1.60342, 38.03)),
    (-42.3309, 2.0, (1.59319, 67.9)),  # 25
    (46.106, 3.0, None),
    (-147.3336, 2.0, (1.72916, 54.61)),
    (82.2884, 4.5, None),
    (74.376, 5.0, (1.54814, 45.51)),
    (-844.3085, 0.5, None),  # 30
    (131.382, 6.5, (1.60342, 38.03)),
    (-38.7345, 2.0, (1.95, 29.37)),
    (-97.2215, 14.21, None),
    (INF, 2.0, (1.5168, 63.88)),
    (INF, 73.791, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US9405094B2/example-1")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
