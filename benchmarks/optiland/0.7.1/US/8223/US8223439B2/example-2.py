"""US8223439B2/example-2: wide-angle lens, 11 elements, 15.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 15.5 / 2.8
HALF_FIELD = 87.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.5, 2.7, (1.83481, 42.7)),  # 1
    (18.8, 10.03, None),
    (83.55, 2.3, (1.48749, 70.2)),
    (12.582, 5.08, None),
    (527.335, 1.2, (1.43875, 95)),  # 5
    (26.822, 4.49, (1.8061, 33.3)),
    (-35.181, 0.5, None),
    (-36.979, 2.47, (1.56219, 44.5)),
    (-15.301, 3.36, (1.83495, 42.7)),
    (76.94, 6.97, None),  # 10
    (-58.118, 0.33, None),  # 11: stop
    (30.748, 7.12, (1.62401, 41.5)),
    (-40.99, 4.37, None),
    (324.265, 1.2, (1.834, 37.2)),
    (26.924, 4.11, (1.497, 81.5)),  # 15
    (-25.385, 0.11, None),
    (43.156, 5.75, (1.43875, 95)),
    (-14.973, 2.4, (1.8061, 33.3)),
    (-33.655, 40.773252, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8223439B2/example-2")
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
