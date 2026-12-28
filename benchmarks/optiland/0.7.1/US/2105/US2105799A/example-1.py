"""US2105799A/example-1: camera lens, 5 elements, 1 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.4323, 0.05717, (1.589, 61.2)),  # 1
    (-12.234, 0.00407, None),
    (0.5424, 0.0407, (1.6375, 56.1)),
    (0.8521, 0.04884, None),
    (-0.7238, 0.01647, (1.6045, 37.8)),  # 5
    (0.3293, 0.04179, None),
    (INF, 0.03999, None),  # 7: stop
    (-2.0391, 0.02849, (1.5145, 54.7)),
    (0.3905, 0.07442, (1.6025, 59.5)),
    (-0.3935, 0.8186, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2105799A/example-1")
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
