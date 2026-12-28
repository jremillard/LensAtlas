"""US10228534B2/example-1: telephoto lens, 16 elements, 392.55 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 392.55 / 2.9
HALF_FIELD = 3.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (150.642, 16.15, (1.5927, 35.3)),  # 1
    (730.042, 100.0, None),
    (107.703, 14.79, (1.43387, 95.1)),
    (-328.442, 0.27, None),
    (-318.403, 3.0, (1.85478, 24.8)),  # 5
    (87.265, 3.08, None),
    (88.737, 12.63, (1.43387, 95.1)),
    (-1026.629, 35.0, None),
    (68.568, 6.1, (1.89286, 20.4)),
    (127.179, 5.0, None),  # 10
    (68.368, 2.3, (1.65412, 39.7)),
    (43.418, 1.15, None),
    (48.83, 7.97, (1.43387, 95.1)),
    (133.424, 7.57, None),
    (INF, 5.89, None),  # 15: stop
    (-3151.717, 1.87, (1.91082, 35.3)),
    (61.271, 30.34, None),
    (97.234, 1.76, (1.92286, 20.9)),
    (63.011, 9.17, (1.56732, 42.8)),
    (-96.758, 1.07, None),  # 20
    (110.488, 4.14, (1.85025, 30.1)),
    (-106.157, 1.44, (1.59522, 67.7)),
    (36.77, 5.26, None),
    (-77.293, 1.47, (1.72916, 54.7)),
    (75.82, 4.11, None),  # 25
    (89.505, 10.0, (1.64769, 33.8)),
    (-216.973, 0.15, None),
    (77.954, 12.44, (1.738, 32.3)),
    (-58.563, 2.0, (1.80809, 22.8)),
    (INF, 65.15, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-1")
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
