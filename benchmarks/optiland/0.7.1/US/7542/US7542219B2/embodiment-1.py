"""US7542219B2/embodiment-1: camera lens, 6 elements, 67.74 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 67.74 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.47, 4.39, (1.69799, 55.5)),  # 1
    (112.728, 0.17, None),
    (19.182, 4.08, (1.68159, 57.5)),
    (33.855, 3.8, None),
    (40.345, 1.15, (1.79425, 25.5)),  # 5
    (13.258, 6.561, None),
    (INF, 2.779, None),  # 7: stop
    (-25.121, 1.0, (1.67648, 44)),
    (-91.171, 1.6, (1.54354, 60.1)),
    (-46.171, 2.8, None),  # 10
    (112.557, 2.4, (1.801, 35)),
    (-49.502, 37.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7542219B2/embodiment-1")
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
