"""US8427763B2/table-17: camera lens, 9 elements, 32 mm, f/1.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 32 / 1.23
HALF_FIELD = 14.935

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.2403, 5.5, (1.59319, 67.87)),  # 1
    (320.9635, 0.3, None),
    (23.0116, 4.3, (1.59319, 67.87)),
    (61.743, 0.1, None),
    (21.5169, 5.2, (1.816, 46.62)),  # 5
    (22.0129, 1.3, None),
    (55.3189, 1.3, (1.6727, 32.1)),
    (10.6045, 4.9, None),
    (INF, 4.0, None),  # 9: stop
    (-11.2748, 1.3, (1.69895, 30.13)),  # 10
    (55.2195, 4.5, (1.883, 40.76)),
    (-18.8925, 0.1, None),
    (301.4844, 2.85, (1.755, 52.32)),
    (-34.5531, 1.2, None),
    (41.3343, 4.3, (1.883, 40.76)),  # 15
    (-31.0688, 1.4, (1.76182, 26.52)),
    (458.1219, 7.9043, None),
    (INF, 1.0, (1.5168, 64.1)),
    (INF, 1.5, None),
    (INF, 1.87, (1.5168, 64.1)),  # 20
    (INF, 0.4, None),
    (INF, 0.7, (1.5168, 64.1)),
    (INF, 0.499965, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427763B2/table-17")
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
