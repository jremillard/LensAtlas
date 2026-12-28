"""US12399353B2/example-5: telephoto lens, 19 elements, 587.998 mm, f/4.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 587.998 / 4.11
HALF_FIELD = 2.09971

ROWS = [  # radius, thickness, (index, Abbe number)
    (320.9434, 9.6, (1.5186, 69.89)),  # 1
    (1936.3786, 40.0, None),
    (197.3125, 12.4, (1.433837, 95.16)),
    (1249.9826, 92.9991, None),
    (139.4073, 11.2, (1.433837, 95.16)),  # 5
    (-595.5149, 0.1, None),
    (-679.6046, 2.7, (1.77047, 29.74)),
    (257.1482, 46.6155, None),
    (111.7807, 8.9, (1.66382, 27.35)),
    (-211.8183, 0.1, None),  # 10
    (-214.3458, 1.8, (1.720467, 34.71)),
    (63.9295, 8.0, (1.437001, 95.1)),
    (643.8176, 11.7675, None),
    (78.4833, 5.5, (1.49782, 82.57)),
    (379.7982, 4.7905, None),  # 15
    (1600.817, 1.5, (1.7725, 49.62)),
    (54.9089, 13.3307, None),
    (INF, 46.4752, None),  # 18: stop
    (149.0722, 3.5, (1.552981, 55.07)),
    (-96.248, 4.5, None),  # 20
    (114.2466, 3.0, (1.922859, 20.88)),
    (-195.3936, 1.2, (1.49782, 82.57)),
    (27.7113, 4.6409, None),
    (-60.3668, 1.2, (1.72916, 54.61)),
    (78.7651, 4.925, None),  # 25
    (43.5209, 1.5, (1.6968, 55.52)),
    (26.5639, 5.7, (1.654115, 39.68)),
    (-233.7026, 0.1, None),
    (71.9613, 5.0, (1.654115, 39.68)),
    (-41.4429, 1.5, (1.80809, 22.74)),  # 30
    (171.1519, 25.5905, None),
    (63.7147, 7.5, (1.60342, 38.03)),
    (-38.1075, 1.5, (1.910822, 35.25)),
    (300.4346, 49.672742, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12399353B2/example-5")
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
