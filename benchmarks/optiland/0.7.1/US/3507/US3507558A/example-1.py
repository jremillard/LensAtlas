"""US3507558A/example-1: camera lens, 8 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.2117, 0.10833, (1.713, 53.9)),  # 1
    (INF, 0.00278, None),
    (1.3889, 0.06111, (1.5168, 64.2)),
    (0.4778, 0.31111, None),
    (0.8945, 0.22778, (1.66755, 41.9)),  # 5
    (-1.5278, 0.29167, (1.51454, 54.62)),
    (0.9444, 0.05592, None),
    (INF, 0.0913, None),  # 8: stop
    (-0.5992, 0.02778, (1.7847, 26.1)),
    (1.0775, 0.19444, (1.74443, 49.4)),  # 10
    (-0.7172, 0.00278, None),
    (-3.0556, 0.08333, (1.76684, 46.2)),
    (-1.0691, 0.00278, None),
    (3.6111, 0.06944, (1.744, 44.9)),
    (-2.1958, 1.1337, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3507558A/example-1")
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
