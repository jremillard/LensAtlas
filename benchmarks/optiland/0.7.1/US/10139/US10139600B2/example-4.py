"""US10139600B2/example-4: camera lens, 14 elements, 108.71 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 108.71 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (107.308, 4.1739, (1.95375, 32.32)),  # 1
    (456.5514, 0.0916, None),
    (91.2967, 6.8951, (1.53775, 74.7)),
    (-213.6548, 1.7216, (1.56732, 42.82)),
    (47.0462, 5.3074, (1.883, 40.76)),  # 5
    (109.264, 1.7362, None),
    (211.7188, 1.7016, (1.6398, 34.47)),
    (31.7422, 9.0693, (1.53775, 74.7)),
    (537.2566, 7.3712, None),
    (INF, 4.8321, None),  # 10: stop
    (-461.3564, 2.8696, (1.95906, 17.47)),
    (-82.1465, 1.298, (1.8515, 40.78)),
    (54.5189, 20.4938, None),
    (-356.0335, 4.4264, (1.53775, 74.7)),
    (-43.5657, 1.541, (1.68893, 31.07)),  # 15
    (-121.0697, 0.0457, None),
    (47.6863, 12.8904, (1.59522, 67.73)),
    (-76.6387, 1.9783, (1.72825, 28.46)),
    (69.6963, 6.6427, None),
    (101.0643, 6.808, (2.001, 29.13)),  # 20
    (-103.6279, 18.9064, None),
    (-37.0799, 1.6096, (1.5168, 64.2)),
    (-152.7629, 22.3, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.016, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139600B2/example-4")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
