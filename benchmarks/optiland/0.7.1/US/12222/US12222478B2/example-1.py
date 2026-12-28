"""US12222478B2/example-1: telephoto lens, 14 elements, 101.836 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 101.836 / 1.45
HALF_FIELD = 11.929

ROWS = [  # radius, thickness, (index, Abbe number)
    (196.2322, 5.196, (1.59349, 67)),  # 1
    (2286.1815, 0.1, None),
    (106.1131, 8.799, (1.49782, 82.57)),
    (-590.5812, 0.1, None),
    (69.8793, 12.053, (1.49782, 82.57)),  # 5
    (-214.2463, 3.5, (1.72047, 34.71)),
    (180.9613, 7.73, None),
    (-154.4937, 4.0, (1.6594, 26.87)),
    (-81.0152, 2.5, (1.48749, 70.32)),
    (47.8415, 16.973, None),  # 10
    (60.7242, 7.163, (2.001, 29.13)),
    (-460.3383, 0.1, None),
    (208.4116, 7.434, (1.6524, 55.27)),
    (-53.4087, 1.8, (1.69895, 30.13)),
    (29.0458, 5.561, None),  # 15
    (INF, 1.6, None),  # 16: stop
    (147.6794, 6.054, (1.59319, 67.9)),
    (-46.4486, 0.1, None),
    (-46.8596, 1.6, (1.72047, 34.71)),
    (25.2268, 8.064, (1.7725, 49.62)),  # 20
    (-295.7416, 2.754, None),
    (-48.0556, 1.8, (1.58144, 40.98)),
    (109.5213, 5.418, (2.001, 29.13)),
    (-58.1271, 40.419886, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12222478B2/example-1")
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
