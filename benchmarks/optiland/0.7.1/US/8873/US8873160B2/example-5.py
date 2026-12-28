"""US8873160B2/example-5: telephoto lens, 13 elements, 101.25 mm, f/4.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 101.25 / 4.39
HALF_FIELD = 6.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (1850.029, 4.5, (1.68479, 30.22)),  # 1
    (-45.61, 0.1, None),
    (56.684, 3.59, (1.64657, 58.01)),
    (-239.131, 1.3, None),
    (-46.644, 1.6, (1.84666, 23.78)),  # 5
    (1439.275, 0.1, None),
    (20.917, 4.06, (1.49167, 69.75)),
    (107.01, 3.24, None),
    (137.127, 1.2, (1.72833, 45.39)),
    (14.79, 3.02, None),  # 10
    (-49.22, 1.2, (1.6446, 33.92)),
    (15.367, 3.07, (1.8559, 26.7)),
    (-124.726, 3.66, None),
    (INF, 7.16, None),  # 14: stop
    (61.593, 2.96, (1.48846, 70.14)),  # 15
    (-36.63, 0.1, None),
    (-2774.053, 4.0, (1.66549, 57.14)),
    (-18.127, 1.2, (1.84666, 23.78)),
    (-44.282, 0.97, None),
    (63.092, 1.2, (1.71258, 55.27)),  # 20
    (17.768, 29.46, None),
    (-25.769, 1.2, (1.54244, 64.64)),
    (302855.432, 4.5, (1.6818, 30.39)),
    (-25.09, 25.18, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8873160B2/example-5")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
