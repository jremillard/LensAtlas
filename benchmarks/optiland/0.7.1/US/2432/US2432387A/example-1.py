"""US2432387A/example-1: camera lens, 4 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.8, 12.3, (1.611, 58.8)),  # 1
    (655.5, 0.7, None),
    (46.7, 10.6, (1.611, 58.8)),
    (61.8, 12.9, None),
    (-201, 3.7, (1.72, 29.3)),  # 5
    (35.4, 9.2, None),
    (INF, 4.0, None),  # 7: stop
    (83.3, 23.2, (1.734, 51.1)),
    (-63.9, 63.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2432387A/example-1")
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
