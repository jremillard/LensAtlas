"""US10274704B2/example-6: camera lens, 13 elements, 108.45 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 108.45 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (109.6984, 4.4102, (1.883, 40.76)),  # 1
    (732.2274, 0.0916, None),
    (74.5741, 3.23, (1.5168, 64.2)),
    (54.8374, 5.5204, (1.72366, 55.32)),
    (154.0016, 2.6253, None),  # 5
    (9667.1715, 2.1762, (1.62992, 35.01)),
    (36.7805, 9.6345, (1.53775, 74.7)),
    (-617.5831, 8.1424, None),
    (INF, 4.8056, None),  # 9: stop
    (-302.0827, 3.1284, (1.95906, 17.47)),  # 10
    (-64.3972, 1.298, (1.8515, 40.78)),
    (51.2655, 19.5936, None),
    (-165.734, 4.426, (1.53775, 74.7)),
    (-39.071, 1.5407, (1.68893, 31.07)),
    (-61.1346, 0.0457, None),  # 15
    (57.8453, 9.6696, (1.59522, 67.73)),
    (-35.6863, 1.7485, (1.72825, 28.46)),
    (109.5262, 12.77, None),
    (166.2597, 6.8084, (2.001, 29.13)),
    (-70.0666, 14.0757, None),  # 20
    (-45.1738, 1.6096, (1.5168, 64.2)),
    (148.8755, 25.3489, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.011, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274704B2/example-6")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
print(json.dumps(out))
