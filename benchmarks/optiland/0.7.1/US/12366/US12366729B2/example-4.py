"""US12366729B2/example-4: telephoto lens, 18 elements, 489.999 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 489.999 / 4.12
HALF_FIELD = 2.4973

ROWS = [  # radius, thickness, (index, Abbe number)
    (605.7714, 7.7, (1.5186, 69.89)),  # 1
    (-1237.2872, 0.1, None),
    (174.2647, 11.0, (1.433852, 95.25)),
    (1248.1242, 90.0, None),
    (139.4073, 9.5, (1.433852, 95.25)),  # 5
    (-394.6806, 0.1, None),
    (-416.7878, 3.0, (1.68376, 37.64)),
    (311.9273, 38.0387, None),
    (264.0151, 5.5, (1.66382, 27.35)),
    (-220.4922, 0.1, None),  # 10
    (-227.6958, 1.8, (1.749504, 35.33)),
    (61.1365, 7.0, (1.49782, 82.57)),
    (347.8815, 55.7987, None),
    (88.5914, 4.7, (1.618, 63.34)),
    (2512.1476, 5.2588, None),  # 15
    (55.3644, 3.4, (1.71736, 29.57)),
    (486.2738, 1.8, (1.90265, 35.77)),
    (40.1605, 4.5377, None),
    (INF, 7.1393, None),  # 19: stop
    (-128.7433, 1.8, (1.910822, 35.25)),  # 20
    (138.3499, 1.7366, None),
    (-99.4862, 3.6, (1.846663, 23.78)),
    (-40.3762, 1.8, (1.49782, 82.57)),
    (210.1593, 4.6, None),
    (95.7887, 2.8, (1.654115, 39.68)),  # 25
    (940.3466, 47.9268, None),
    (60.3348, 6.5, (1.7725, 49.62)),
    (-164.6556, 12.4211, None),
    (INF, 1.5, (1.5168, 63.88)),
    (INF, 1.5214, None),  # 30
    (-554.1343, 1.5, (1.72916, 54.61)),
    (26.9921, 9.8, (1.61266, 44.46)),
    (-33.4928, 1.5, (2.000694, 25.46)),
    (-1558.9711, 49.8394, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12366729B2/example-4")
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
