"""US2441093A/example-2: camera lens, 5 elements, 100 mm, f/6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 6.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.8, 3.39, (1.572, 57.4)),  # 1
    (-34.8, 0.98, (1.617, 38.5)),
    (61.3, 8.76, None),
    (17.7, 1.67, (1.62, 60.3)),
    (23.6, 6.75, None),  # 5
    (INF, 20.0, None),  # 6: stop
    (-11.2, 0.98, (1.755, 47.2)),
    (-64.9, 0.05, None),
    (190.9, 2.46, (1.575, 41.4)),
    (-17.6, 38.28, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2441093A/example-2")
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
