"""US4514051A/reference-lens-ml2: camera lens, 6 elements, 51.6 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.6 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (41, 4.6, (1.79631, 40.8)),  # 1
    (197.9, 0.1, None),
    (21.4, 4.7, (1.78797, 47.5)),
    (32.6, 1.0, None),
    (51, 1.1, (1.74, 28.2)),  # 5
    (16.2, 7.9, None),
    (INF, 5.2, None),  # 7: stop
    (-16.5, 1.3, (1.74, 28.2)),
    (-100, 5.4, (1.74443, 49.5)),
    (-20.64, 0.1, None),  # 10
    (204.3, 3.45, (1.79631, 40.8)),
    (-49.65, 37.60538, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4514051A/reference-lens-ml2")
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
