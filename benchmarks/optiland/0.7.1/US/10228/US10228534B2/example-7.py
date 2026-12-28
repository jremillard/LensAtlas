"""US10228534B2/example-7: telephoto lens, 15 elements, 392.57 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 392.57 / 2.9
HALF_FIELD = 3.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (272.017, 15.63, (1.53172, 48.8)),  # 1
    (-661.466, 75.0, None),
    (161.777, 18.72, (1.43387, 95.1)),
    (-196.205, 0.2, None),
    (-199.53, 4.3, (1.738, 32.3)),  # 5
    (281.165, 0.5, None),
    (92.859, 12.89, (1.43387, 95.1)),
    (395.372, 50.0, None),
    (91.563, 6.68, (1.92286, 18.9)),
    (21270.468, 1.8, (1.85478, 24.8)),  # 10
    (53.19, 17.97, None),
    (INF, 34.43, None),  # 12: stop
    (72.592, 5.63, (1.59522, 67.7)),
    (-269.274, 1.7, (1.51633, 64.1)),
    (189.489, 7.36, None),  # 15
    (133.885, 4.62, (1.84666, 23.8)),
    (-109.073, 1.71, (1.6516, 58.5)),
    (41.354, 3.05, None),
    (-76.188, 1.63, (1.883, 40.8)),
    (142.443, 11.01, None),  # 20
    (523.344, 5.91, (1.6134, 44.3)),
    (-41.876, 2.0, (1.69895, 30.1)),
    (-87.849, 17.3, None),
    (86.521, 9.2, (1.6134, 44.3)),
    (-70.765, 1.91, (1.80809, 22.8)),  # 25
    (-141.307, 60.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10228534B2/example-7")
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
