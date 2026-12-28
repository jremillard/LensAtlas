"""US10254520B2/example-4: camera lens, 18 elements, 79.99 mm, f/4.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 79.99 / 4.53
HALF_FIELD = 14.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (67.047, 1.809, (1.84666, 23.8)),  # 1
    (51.276, 0.197, None),
    (52.188, 7.381, (1.49782, 82.57)),
    (256.459, 0.1, None),
    (105.571, 5.077, (1.48749, 70.31)),  # 5
    (-828.866, 2.0, None),
    (86.6, 1.0, (1.6968, 55.52)),
    (29.932, 9.019, None),
    (-51.861, 1.0, (1.456, 91.36)),
    (104.632, 15.308, None),  # 10
    (46.766, 4.902, (1.84666, 23.8)),
    (-113.685, 5.507, None),
    (-70.862, 7.42, (1.456, 91.36)),
    (-52.828, 1.0, (1.79504, 28.69)),
    (329.341, 2.504, None),  # 15
    (-34.709, 1.0, (1.902, 25.26)),
    (-86.976, 11.236, None),
    (INF, 1.0, None),  # 18: stop
    (137.08, 4.554, (1.49782, 82.57)),
    (-47.877, 1.999, None),  # 20
    (67.075, 3.927, (1.95, 29.37)),
    (27.764, 6.518, (1.6393, 44.83)),
    (-137.693, 24.332, None),
    (-35.058, 1.0, (1.68893, 31.16)),
    (-79.902, 0.1, None),  # 25
    (54.365, 4.553, (1.49782, 82.57)),
    (-247.547, 8.1, None),
    (-106.325, 2.409, (1.90265, 35.72)),
    (-58.138, 17.732, None),
    (97.294, 2.0, (1.85026, 32.35)),  # 30
    (18.103, 8.42, (1.78472, 25.64)),
    (1118.256, 3.259, None),
    (-34.479, 2.0, (1.90366, 31.27)),
    (-96.844, 39.016876, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10254520B2/example-4")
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
