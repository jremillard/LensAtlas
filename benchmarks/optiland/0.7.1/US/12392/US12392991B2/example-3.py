"""US12392991B2/example-3: telephoto lens, 16 elements, 131 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 131 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (94.549, 5.77, (1.92286, 20.9)),  # 1
    (195.625, 0.2, None),
    (60.642, 10.59, (1.497, 81.5)),
    (341.785, 0.2, None),
    (49.687, 10.32, (1.497, 81.5)),  # 5
    (240.913, 2.5, (1.77047, 29.7)),
    (34.682, 3.19, None),
    (47.542, 10.5, (1.497, 81.5)),
    (-109.842, 2.0, (1.95375, 32.3)),
    (-479.909, 3.5, None),  # 10
    (INF, 3.05, None),  # 11: stop
    (-925.883, 1.6, (1.59349, 67)),
    (38.997, 22.18, None),
    (124.81, 1.3, (1.8081, 22.8)),
    (27.897, 6.15, (1.883, 40.8)),  # 15
    (-553.811, 2.0, None),
    (195.915, 3.98, (1.8081, 22.8)),
    (-46.407, 1.2, (1.72342, 38)),
    (39.388, 2.84, None),
    (-800.989, 1.25, (1.84666, 23.8)),  # 20
    (94.152, 2.0, None),
    (38.004, 9.78, (1.56384, 60.7)),
    (-65.608, 7.6, None),
    (-50.619, 1.65, (1.48749, 70.2)),
    (62.722, 0.2, None),  # 25
    (47.145, 7.54, (1.8081, 22.8)),
    (-114.41, 7.29, None),
    (-35.06, 2.98, (1.90366, 31.3)),
    (-70.011, 12.25, None),
    (INF, 1.5, (1.51633, 64.1)),  # 30
    (INF, 0.4, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392991B2/example-3")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
