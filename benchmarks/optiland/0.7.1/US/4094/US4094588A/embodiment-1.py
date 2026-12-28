"""US4094588A/embodiment-1: camera lens, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.6147, 0.1158, (1.6204, 60.3)),  # 1
    (2.9052, 0.0019, None),
    (0.4738, 0.0777, (1.6935, 50.8)),
    (0.8002, 0.0468, None),
    (1.0617, 0.0203, (1.5814, 40.8)),  # 5
    (0.2764, 0.1845, None),
    (INF, 0.1512, None),  # 7: stop
    (-0.2984, 0.0193, (1.7552, 27.5)),
    (15.8469, 0.116, (1.6935, 53.3)),
    (-0.5113, 0.0019, None),  # 10
    (-1.0617, 0.089, (1.8061, 40.9)),
    (-0.4676, 0.0023, None),
    (1.8784, 0.057, (1.6935, 50.8)),
    (-2.2973, 0.743, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4094588A/embodiment-1")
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
