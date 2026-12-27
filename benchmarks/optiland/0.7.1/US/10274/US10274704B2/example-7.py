"""US10274704B2/example-7: camera lens, 13 elements, 114.5 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 114.5 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (104.6453, 6.0955, (1.94, 28.45)),  # 1
    (650.9586, 0.4826, None),
    (62.2091, 7.7235, (1.497, 81.61)),
    (161.7608, 2.4154, None),
    (1867.0558, 1.9316, (1.69654, 30.25)),  # 5
    (47.5915, 4.3474, None),
    (75.9174, 3.8636, (1.497, 81.61)),
    (160.1419, 12.0754, None),
    (95.0491, 1.6043, (1.57116, 41.66)),
    (31.1001, 12.569, (1.618, 63.33)),  # 10
    (-240.9588, 5.3126, None),
    (INF, 6.762, None),  # 12: stop
    (-116.0939, 3.139, (1.95906, 17.47)),
    (-54.272, 1.4586, (1.70197, 35.65)),
    (48.4916, 6.2791, None),  # 15
    (-118.0709, 3.8644, (1.497, 81.61)),
    (-62.1677, 19.908, None),
    (83.789, 8.694, (1.79065, 48.94)),
    (-50.9544, 3.8744, (1.72177, 28.91)),
    (-161.0091, 0.0479, None),  # 20
    (-199.5179, 7.2454, (1.90486, 37.51)),
    (-81.9311, 7.8732, None),
    (-58.8558, 1.9799, (1.55999, 43.75)),
    (133.3033, 28.8163, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.0189, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274704B2/example-7")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))
