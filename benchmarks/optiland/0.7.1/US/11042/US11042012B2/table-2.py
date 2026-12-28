"""US11042012B2/table-2: telephoto lens, 18 elements, 490 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 490 / 4.12
HALF_FIELD = 2.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (246.184, 9.84, (1.59349, 67)),  # 1
    (7777.408, 144.07, None),
    (90.915, 12.21, (1.437, 95.1)),
    (-527.016, 0.0, None),
    (-527.016, 1.85, (1.8061, 33.3)),  # 5
    (112.626, 0.14, None),
    (80.019, 8.3, (1.437, 95.1)),
    (289.154, 26.22, None),
    (73.539, 3.98, (1.92286, 18.9)),
    (116.802, 0.15, None),  # 10
    (84.384, 2.1, (1.83481, 42.7)),
    (39.915, 11.42, (1.437, 95.1)),
    (217.108, 6.41, None),
    (INF, 3.77, None),  # 14: stop
    (449.487, 1.6, (1.59522, 67.7)),  # 15
    (69.954, 46.69, None),
    (200.917, 1.3, (1.89286, 20.4)),
    (38.569, 4.77, (1.8061, 33.3)),
    (-622.316, 1.03, None),
    (86.674, 4.54, (1.6668, 33)),  # 20
    (-56.951, 1.3, (1.59522, 67.7)),
    (48.644, 2.97, None),
    (-148.46, 1.1, (1.7725, 49.6)),
    (72.673, 4.75, None),
    (68.402, 3.23, (1.76182, 26.5)),  # 25
    (-451.612, 44.09, None),
    (54.085, 4.62, (1.66565, 35.6)),
    (359.236, 1.6, (1.92286, 20.9)),
    (86.966, 17.75, None),
    (-68.784, 1.6, (1.72916, 54.7)),  # 30
    (238.667, 1.0, None),
    (206.217, 4.27, (1.58144, 40.8)),
    (-83.915, 33.39, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11042012B2/table-2")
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
