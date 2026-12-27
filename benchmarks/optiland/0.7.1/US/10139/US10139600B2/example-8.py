"""US10139600B2/example-8: camera lens, 14 elements, 112.79 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 112.79 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (103.843, 3.7404, (1.95375, 32.32)),  # 1
    (265.6927, 0.1, None),
    (86.0594, 5.9804, (1.59282, 68.62)),
    (-802.598, 0.4828, None),
    (INF, 1.8504, (1.51742, 52.43)),  # 5
    (67.2071, 4.5996, (1.883, 39.22)),
    (189.9282, 1.5273, None),
    (INF, 1.7714, (1.6398, 34.49)),
    (32.7704, 10.0753, (1.55032, 75.5)),
    (INF, 8.1423, None),  # 10
    (INF, 4.9558, None),  # 11: stop
    (-304.0663, 2.6215, (2.1042, 17.02)),
    (-88.3528, 1.2286, (1.883, 39.22)),
    (51.3848, 17.9121, None),
    (-270.58, 4.4432, (1.55032, 75.5)),  # 15
    (-47.6213, 1.6334, (1.68893, 31.16)),
    (-103.0283, 0.1, None),
    (51.446, 8.7496, (1.59282, 68.62)),
    (-76.6667, 1.8404, (1.76182, 26.61)),
    (76.6667, 12.3269, None),  # 20
    (121.5127, 6.9511, (2.001, 29.13)),
    (-94.5159, 20.4244, None),
    (-42.7014, 1.5636, (1.5168, 64.2)),
    (-236.9069, 21.9965, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.014, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139600B2/example-8")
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
