"""US10274704B2/example-8: camera lens, 13 elements, 96.69 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 96.69 / 2.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (92.0791, 3.6536, (1.755, 52.32)),  # 1
    (582.1007, 0.009, None),
    (84.2893, 1.7494, (1.5168, 64.2)),
    (44.6695, 5.2204, (1.883, 40.76)),
    (121.3438, 1.9515, None),  # 5
    (351.0534, 1.7839, (1.6398, 34.47)),
    (28.4561, 9.7577, (1.53775, 74.7)),
    (7722.3452, 4.5671, None),
    (INF, 3.9146, None),  # 9: stop
    (-332.6098, 2.7206, (1.95906, 17.47)),  # 10
    (-65.0147, 1.1831, (1.8515, 40.78)),
    (48.9277, 18.0916, None),
    (-106.6363, 4.1847, (1.53775, 74.7)),
    (-31.3357, 1.4351, (1.68893, 31.07)),
    (-63.8641, 0.0433, None),  # 15
    (50.0226, 12.1894, (1.59522, 67.73)),
    (-39.328, 1.8709, (1.72151, 29.23)),
    (94.1394, 7.1162, None),
    (142.3173, 6.5254, (2.001, 29.13)),
    (-72.9233, 17.8346, None),  # 20
    (-35.7443, 1.5526, (1.48749, 70.24)),
    (-499.7198, 23.9112, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0152, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274704B2/example-8")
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
