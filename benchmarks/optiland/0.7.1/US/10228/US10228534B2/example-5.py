"""US10228534B2/example-5: telephoto lens, 15 elements, 489.05 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 489.05 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (256.651, 12.3, (1.53172, 48.8)),  # 1
    (-898.293, 100.0, None),
    (123.678, 14.23, (1.43387, 95.1)),
    (-250.852, 0.3, None),
    (-236.67, 3.5, (1.738, 32.3)),  # 5
    (159.068, 1.0, None),
    (73.782, 12.65, (1.43387, 95.1)),
    (562.749, 1.0, None),
    (50.236, 3.5, (1.738, 32.3)),
    (44.936, 47.2, None),  # 10
    (81.633, 7.02, (1.80809, 22.8)),
    (-345.17, 2.0, (1.90366, 31.3)),
    (59.571, 12.67, None),
    (INF, 24.67, None),  # 14: stop
    (72.373, 1.85, (1.90366, 31.3)),  # 15
    (70.798, 3.44, (1.53775, 74.7)),
    (618.776, 2.0, None),
    (112.273, 3.56, (1.84666, 23.8)),
    (-85.446, 1.61, (1.7725, 49.6)),
    (43.801, 3.33, None),  # 20
    (-71.87, 1.5, (1.91082, 35.3)),
    (7154.26, 12.83, None),
    (-86.248, 2.42, (1.6134, 44.3)),
    (-66.648, 20.0, None),
    (134.333, 8.24, (1.673, 38.1)),  # 25
    (-50.197, 1.8, (1.80809, 22.8)),
    (-115.724, 106.46, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-5")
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
