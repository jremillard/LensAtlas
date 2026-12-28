"""US2627204A/example-2: camera lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.63214, 0.05996, (1.62139, 60.3)),  # 1
    (1.76011, 0.004, None),
    (0.43828, 0.06395, (1.65953, 57)),
    (1.0868, 0.07195, None),
    (0.97029, 0.04896, (1.64691, 33.9)),  # 5
    (0.27096, 0.09393, None),
    (INF, 0.09493, None),  # 7: stop
    (-0.26444, 0.02198, (1.63652, 35.5)),
    (0.77003, 0.09693, (1.69347, 53.5)),
    (-0.37233, 0.003, None),  # 10
    (3.76623, 0.07794, (1.72381, 38)),
    (-0.79382, 0.6972, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2627204A/example-2")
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
