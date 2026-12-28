"""US2670659A/example-2: camera lens, 5 elements, 1 mm, f/5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 5.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.23539, 0.05347, (1.59142, 58.4)),  # 1
    (0.47846, 0.00164, None),
    (0.23539, 0.01601, (1.728, 28.4)),
    (0.17538, 0.07302, None),
    (INF, 0.05001, None),  # 5: stop
    (-0.23539, 0.01177, (1.51443, 54.7)),
    (1.01977, 0.05243, (1.65953, 57)),
    (-0.20191, 0.00779, None),
    (-0.17538, 0.01601, (1.60266, 38.4)),
    (-0.23539, 0.8447, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2670659A/example-2")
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
