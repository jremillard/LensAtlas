"""US10754169B2/embodiment-2: camera lens, 11 elements, 98 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 98 / 2.06
HALF_FIELD = 12.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (72.817, 4.49, (1.91082, 35.3)),  # 1
    (188.084, 0.15, None),
    (34.437, 9.01, (1.59522, 67.7)),
    (180.663, 4.44, None),
    (223.1, 2.4, (1.738, 32.3)),  # 5
    (25.883, 16.65, None),
    (55.885, 1.2, (1.76182, 26.5)),
    (23.989, 5.86, (1.8515, 40.8)),
    (163.506, 2.5, None),
    (INF, 1.5, None),  # 10: stop
    (-335.995, 1.0, (1.6398, 34.5)),
    (76.326, 1.92, None),
    (-114.883, 4.37, (1.80809, 22.8)),
    (-25.404, 1.0, (1.673, 38.1)),
    (47.468, 3.5, None),  # 15
    (70.991, 5.64, (1.72916, 54.7)),
    (-35.412, 1.2, (1.84666, 23.8)),
    (-111.302, 8.38, None),
    (97.2, 3.88, (1.84666, 23.8)),
    (-1041.667, 39.99, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754169B2/embodiment-2")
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
