"""US10274704B2/example-10: camera lens, 14 elements, 106.71 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 106.71 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (106.5998, 3.9096, (1.95375, 32.32)),  # 1
    (265.6927, 0.1, None),
    (112.611, 5.1274, (1.603, 65.44)),
    (-630.208, 0.3656, None),
    (INF, 1.7122, (1.56732, 42.82)),  # 5
    (51.4992, 5.5274, (1.883, 39.22)),
    (162.4926, 1.753, None),
    (INF, 1.7714, (1.6398, 34.49)),
    (28.3591, 11.0504, (1.603, 65.44)),
    (INF, 6.0649, None),  # 10
    (INF, 4.9771, None),  # 11: stop
    (-268.9987, 3.434, (1.95906, 17.47)),
    (-57.8574, 1.2286, (1.8515, 40.78)),
    (52.2808, 18.5116, None),
    (-266.3385, 4.7808, (1.55032, 75.5)),  # 15
    (-39.7875, 1.5316, (1.68893, 31.16)),
    (-103.6836, 0.1, None),
    (44.3141, 10.4064, (1.59282, 68.62)),
    (-76.6672, 1.84, (1.76182, 26.61)),
    (76.6672, 9.7185, None),  # 20
    (106.0692, 6.0244, (2.001, 29.13)),
    (-108.3094, 19.9063, None),
    (-34.7316, 1.5636, (1.5168, 64.2)),
    (-114.9974, 23.8507, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.0201, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274704B2/example-10")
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
