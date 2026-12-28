"""US8427762B2/example-4: telephoto lens, 10 elements, 133.3 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 133.3 / 2.06
HALF_FIELD = 9.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (69.402, 10.56, (1.59282, 68.6)),  # 1
    (-1157.708, 0.15, None),
    (69.524, 5.89, (1.84666, 23.9)),
    (181.327, 1.78, None),
    (558.435, 3.5, (1.8, 29.8)),  # 5
    (32.649, 13.67, (1.55332, 71.7)),
    (310.611, 0.15, None),
    (25.606, 3.5, (1.51633, 64.1)),
    (23.843, 11.87, None),
    (INF, 3.26, None),  # 10: stop
    (-387.775, 7.83, (1.84666, 23.9)),
    (-37.589, 2.0, (1.79952, 42.2)),
    (45.068, 21.84, None),
    (-55.751, 2.0, (1.7552, 27.5)),
    (73.482, 9.26, (1.804, 46.6)),  # 15
    (-55.518, 1.57, None),
    (83.836, 8.21, (1.883, 40.8)),
    (-1879.098, 51.86, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427762B2/example-4")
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
