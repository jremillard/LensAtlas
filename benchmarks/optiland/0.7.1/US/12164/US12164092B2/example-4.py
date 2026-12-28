"""US12164092B2/example-4: telephoto lens, 22 elements, 105 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 105 / 4.6
HALF_FIELD = 11.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (107.6827, 7.892, (1.6172, 53.97)),  # 1
    (394.9933, 0.1, None),
    (159.0936, 2.7, (1.65412, 39.68)),
    (63.4813, 0.4, None),
    (63.2835, 13.01, (1.43385, 95.23)),  # 5
    (2117.9666, 1.133, None),
    (-497.9468, 3.142, (1.75211, 25.05)),
    (-77.215, 1.2, (1.801, 34.92)),
    (-1507.8397, 2.012, None),
    (-227.5884, 1.2, (1.741, 52.76)),  # 10
    (44.1738, 3.305, (1.95, 29.37)),
    (88.158, 3.0, None),
    (856.2252, 1.2, (1.755, 52.33)),
    (154.4691, 39.278, None),
    (90.7956, 4.667, (1.49782, 82.57)),  # 15
    (-91.3253, 0.1, None),
    (82.4837, 4.664, (1.5168, 64.13)),
    (-91.7339, 1.273, (1.90265, 35.77)),
    (3838.7049, 5.889, None),
    (INF, 4.004, None),  # 20: stop
    (-38.3095, 1.201, (1.5927, 35.31)),
    (34.8427, 3.809, (1.78472, 25.64)),
    (248.9195, 5.408, None),
    (-79.5459, 2.986, (1.95, 29.37)),
    (-37.2045, 0.1, None),  # 25
    (132.6307, 5.482, (1.48749, 70.32)),
    (-29.3373, 1.2, (1.84666, 23.88)),
    (-127.7351, 0.1, None),
    (76.9312, 2.621, (1.801, 34.92)),
    (-4278.2232, 18.534, None),  # 30
    (53.5368, 1.2, (1.90265, 35.77)),
    (27.4706, 3.171, None),
    (-253.7258, 2.603, (1.71736, 29.52)),
    (-46.3667, 6.127, None),
    (-48.6736, 1.2, (1.72916, 54.09)),  # 35
    (65.5991, 0.1, None),
    (41.6441, 3.079, (1.71736, 29.52)),
    (294.9036, 5.455, None),
    (236.229, 1.2, (2.00272, 19.32)),
    (166.7882, 54.014, None),  # 40
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12164092B2/example-4")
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
