"""US4099850A/example-5: camera lens, 6 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (356.822, 10.49, (1.62374, 47)),  # 1
    (2169.231, 0.35, None),
    (199.301, 5.594, (1.62041, 60.3)),
    (55.245, 95.455, None),
    (84.965, 9.79, (1.70154, 41.1)),  # 5
    (-187.203, 2.797, None),
    (INF, 16.783, None),  # 7: stop
    (-75.15, 15.734, (1.7552, 27.5)),
    (122.028, 3.846, None),
    (-314.685, 9.441, (1.62041, 60.3)),  # 10
    (-63.217, 0.35, None),
    (286.713, 8.741, (1.58913, 61.2)),
    (-174.126, 137.35, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4099850A/example-5")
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
