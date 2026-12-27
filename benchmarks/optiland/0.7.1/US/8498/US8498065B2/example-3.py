"""US8498065B2/example-3: camera lens, 7 elements, 51.61 mm, f/1.45. Optiland 0.7.1.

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
HALF_FIELD = 23.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.1431, 4.8, (1.882997, 40.76)),  # 1
    (389.5756, 0.3, None),
    (26.8932, 4.5, (2.00069, 25.46)),
    (44.9, 2.2, None),
    (57.4287, 2.0, (1.92286, 20.5)),  # 5
    (19.2263, 8.0, None),
    (INF, 7.8, None),  # 7: stop
    (-18.6558, 1.8, (1.805181, 25.42)),
    (-114.6796, 6.0, (1.788001, 47.37)),
    (-30.1134, 0.3, None),  # 10
    (-114.9741, 6.0, (1.834807, 42.71)),
    (-34.5098, 0.1, None),
    (126.4714, 3.2, (1.804, 46.57)),
    (-161.9377, 38.478266, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8498065B2/example-3")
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
