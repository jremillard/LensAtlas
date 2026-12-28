"""US11415813B2/example-3: camera lens, 16 elements, 79.99 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 79.99 / 2.9
HALF_FIELD = 15.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (111.015, 3.47, (1.91082, 35.3)),  # 1
    (-609.898, 0.3, None),
    (75.405, 3.19, (1.497, 81.5)),
    (1647.947, 1.6, None),
    (-214.471, 1.49, (2.0033, 28.3)),  # 5
    (41.903, 3.07, None),
    (118.024, 4.99, (1.863, 41.5)),
    (-36.087, 1.48, (1.92286, 18.9)),
    (-74.642, 1.42, None),
    (34.162, 3.38, (1.72916, 54.7)),  # 10
    (144.463, 2.79, None),
    (-234.314, 1.18, (2.001, 29.1)),
    (41.516, 2.84, None),
    (-67.027, 1.0, (1.883, 40.8)),
    (30.423, 4.58, (1.92286, 18.9)),  # 15
    (-103.779, 16.39, None),
    (INF, 1.49, None),  # 17: stop
    (220.443, 3.71, (1.755, 52.3)),
    (-49.53, 0.2, None),
    (60.975, 6.73, (1.67, 57.3)),  # 20
    (-21.397, 1.2, (1.75211, 25.1)),
    (-61.158, 1.79, None),
    (-52.086, 4.12, (2.00069, 25.5)),
    (-22.361, 1.1, (1.741, 52.6)),
    (72.458, 26.93, None),  # 25
    (-18.785, 1.5, (1.92286, 18.9)),
    (-268.678, 0.79, None),
    (192.811, 7.45, (1.7725, 49.6)),
    (-32.183, 13.72, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11415813B2/example-3")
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
