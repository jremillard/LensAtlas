"""US10228534B2/example-3: telephoto lens, 15 elements, 584.98 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 584.98 / 4.12
HALF_FIELD = 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (302.631, 13.68, (1.53172, 48.8)),  # 1
    (-1528.554, 150.0, None),
    (111.159, 17.83, (1.43387, 95.1)),
    (-262.152, 0.3, None),
    (-272.66, 3.8, (1.738, 32.3)),  # 5
    (128.018, 0.5, None),
    (82.578, 13.73, (1.43387, 95.1)),
    (648.537, 62.47, None),
    (INF, 1.5, None),  # 9: stop
    (74.152, 9.64, (1.80809, 22.8)),  # 10
    (-92.697, 1.5, (1.90315, 29.8)),
    (56.781, 48.06, None),
    (100.319, 1.8, (1.80809, 22.8)),
    (56.27, 4.4, (1.90366, 31.3)),
    (157.977, 5.05, None),  # 15
    (69.858, 4.69, (1.85478, 24.8)),
    (-79.548, 1.62, (1.76385, 48.5)),
    (39.816, 2.99, None),
    (-78.851, 1.57, (1.91082, 35.3)),
    (119.107, 3.02, None),  # 20
    (122.941, 4.72, (1.51633, 64.1)),
    (-49.179, 2.56, None),
    (-43.755, 1.7, (1.76385, 48.5)),
    (-95.999, 22.67, None),
    (218.669, 8.46, (1.738, 32.3)),  # 25
    (-43.667, 1.9, (1.92286, 18.9)),
    (-79.787, 85.94, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-3")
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
