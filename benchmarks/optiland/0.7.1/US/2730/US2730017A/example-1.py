"""US2730017A/example-1: camera lens, 6 elements, 100 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 4.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.288, 5.183, (1.58987, 61.2)),  # 1
    (-47.056, 1.382, (1.72381, 38)),
    (240.306, 0.494, None),
    (177.947, 1.185, (1.72381, 38)),
    (75.934, 14.82, None),  # 5
    (INF, 10.999, None),  # 6: stop
    (92.523, 2.814, (1.62355, 47)),
    (-116.367, 4.305, None),
    (-17.229, 1.728, (1.58192, 40.8)),
    (40.117, 2.962, (1.75512, 27.5)),  # 10
    (-199.48, 37.203, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2730017A/example-1")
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
