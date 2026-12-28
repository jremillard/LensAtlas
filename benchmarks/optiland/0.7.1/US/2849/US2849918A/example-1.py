"""US2849918A/example-1: camera lens, 6 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.724739, 0.22496, (1.47069, 67.2)),  # 1
    (0.301266, 0.09982, None),
    (0.618629, 0.17491, (1.744, 44.7)),
    (-0.618629, 0.08731, (1.53256, 46)),
    (0.886507, 0.05123, None),  # 5
    (INF, 0.05002, None),  # 6: stop
    (-0.491383, 0.02503, (1.72151, 29.3)),
    (0.528048, 0.15358, (1.66672, 48.4)),
    (-0.520511, 0.00284, None),
    (-1.92832, 0.06257, (1.744, 44.7)),  # 10
    (-0.584018, 1.0061, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2849918A/example-1")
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
