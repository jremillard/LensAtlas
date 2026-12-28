"""US7924511B2/example-2: camera lens, 9 elements, 85 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 85 / 1.44
HALF_FIELD = 14.375

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.6722, 11.2, (1.603, 65.47)),  # 1
    (357.8769, 0.1, None),
    (43.3361, 7.6, (1.804, 46.58)),
    (66.3322, 4.42, None),
    (161.8658, 2.3, (1.6727, 32.11)),  # 5
    (28.5061, 10.7, None),
    (INF, 14.91346, None),  # 7: stop
    (51.3573, 3.6, (1.804, 46.58)),
    (2180.315, 3.3, None),
    (-52.2845, 1.5, (1.60342, 38)),  # 10
    (48.3972, 6.0, None),
    (-43.1588, 1.4, (1.60342, 38)),
    (62.8163, 7.3, (1.804, 46.58)),
    (-41.997, 0.1, None),
    (105.218, 3.4, (1.6968, 55.52)),  # 15
    (-187.318, 2.29346, None),
    (306.5836, 2.0, (1.7725, 49.61)),
    (819.5894, 38.12789, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7924511B2/example-2")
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
