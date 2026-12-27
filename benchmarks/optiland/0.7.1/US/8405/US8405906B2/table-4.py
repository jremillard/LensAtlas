"""US8405906B2/table-4: camera lens, 19 elements, 71.4 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 71.4 / 2.9
HALF_FIELD = 17.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (134.3991, 2.0, (1.85026, 32.35)),  # 1
    (69.5163, 10.0, (1.49782, 82.52)),
    (1018.552, 0.1, None),
    (78.6963, 8.0, (1.49782, 82.52)),
    (724.9624, 0.1, None),  # 5
    (99.2266, 6.0, (1.603001, 65.46)),
    (578.6701, 2.0, None),
    (265.58, 1.8, (1.834, 37.16)),
    (33.0667, 9.019, None),
    (-67.3753, 1.8, (1.49782, 82.52)),  # 10
    (40.5532, 6.0, (1.84666, 23.78)),
    (1668.2091, 4.293, None),
    (-48.6403, 1.8, (1.618, 63.37)),
    (-792.4848, 29.477, None),
    (-14921.701, 4.0, (1.76684, 46.8)),  # 15
    (-88.3869, 0.1, None),
    (102.6474, 8.0, (1.49782, 82.52)),
    (-61.2775, 2.0, (1.85026, 32.35)),
    (-200.0915, 18.951, None),
    (INF, 1.0, None),  # 20: stop
    (60.0, 2.0, (1.85026, 32.35)),
    (45.3031, 8.0, (1.49782, 82.52)),
    (1316.1848, 35.0, None),
    (-149.1501, 4.0, (1.834, 37.16)),
    (-45.8221, 1.5, (1.603001, 65.46)),  # 25
    (65.4819, 5.0, None),
    (124.1362, 2.0, (1.85026, 32.35)),
    (50.939, 7.0, (1.49782, 82.52)),
    (-97.6523, 0.1, None),
    (46.699, 7.0, (1.49782, 82.52)),  # 30
    (-298.0953, 16.171, None),
    (-58.0666, 2.0, (1.696797, 55.52)),
    (-127.9529, 52.968558, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405906B2/table-4")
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
