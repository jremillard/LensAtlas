"""US8498065B2/example-5: camera lens, 8 elements, 51.61 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 51.61 / 1.45
HALF_FIELD = 23.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.5707, 4.6, (1.834807, 42.71)),  # 1
    (1079.5273, 0.1, None),
    (27.8402, 4.5, (1.90366, 31.31)),
    (48.9187, 2.0, None),
    (83.6288, 1.6, (1.805181, 25.42)),  # 5
    (20.602, 9.5, None),
    (INF, 7.7, None),  # 7: stop
    (-19.6349, 1.8, (1.84666, 23.78)),
    (-36.0084, 6.0, (1.754999, 52.32)),
    (-28.9194, 0.2, None),  # 10
    (-100.0147, 4.5, (1.834807, 42.71)),
    (-35.2169, 0.1, None),
    (140.8843, 5.0, (2.0033, 28.27)),
    (-49.8565, 1.5, (1.92286, 18.9)),
    (-391.9566, 38.26443, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8498065B2/example-5")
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
